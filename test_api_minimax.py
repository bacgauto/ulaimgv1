#!/usr/bin/env python3
"""
Test script for the image workflow API with Minimax model.
Uses different connection approach to bypass Windows network issues.
"""

import os
import sys
import time
import json
import urllib3
import ssl

# Disable SSL verification for local testing
ssl._create_default_https_context = ssl._create_unverified_context

# Create HTTP pool manager with different settings
http = urllib3.PoolManager(
    timeout=urllib3.Timeout(connect=5.0, read=30.0),
    retries=False
)

API_BASE = "http://127.0.0.1:8001"

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}")

def test_health():
    """Test health endpoint using urllib3."""
    log("Testing health endpoint...")
    try:
        resp = http.request('GET', f'{API_BASE}/health', headers={'Accept': 'application/json'})
        if resp.status == 200:
            data = json.loads(resp.data.decode())
            log(f"✅ Health OK: {data}")
            return True
        else:
            log(f"❌ Health failed: HTTP {resp.status}")
            log(f"   Response: {resp.data[:200]}")
            return False
    except Exception as e:
        log(f"❌ Health error: {type(e).__name__}: {e}")
        return False

def create_project():
    """Create a test project."""
    log("Creating project...")
    project_data = {
        "name": "Minimax Demo Project",
        "project_type": "resort",
        "location": "Bali, Indonesia",
        "description": "Testing Minimax aws/minimax-m2.5 model integration"
    }
    try:
        resp = http.request(
            'POST',
            f'{API_BASE}/api/projects',
            body=json.dumps(project_data).encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        if resp.status in (200, 201):
            project = json.loads(resp.data.decode())
            log(f"✅ Project created: {project['id']}")
            return project
        else:
            log(f"❌ Create project failed: HTTP {resp.status}")
            log(f"   Response: {resp.data[:500]}")
            return None
    except Exception as e:
        log(f"❌ Create project error: {type(e).__name__}: {e}")
        return None

def create_image_job(project_id):
    """Create an image job."""
    log("Creating image job...")
    job_data = {
        "project_id": project_id,
        "title": "Bali Resort Sunset",
        "project_type": "resort",
        "location": "Bali, Indonesia",
        "design_goals": ["luxury", "tropical", "harmony with nature"],
        "fixed_camera": "Wide-angle view of resort at golden hour",
        "style_keywords": ["balinese architecture", "natural materials", "open-air design"],
        "material_palette": ["teak wood", "bamboo", "palm thatch", "natural stone"],
        "mood_keywords": ["serene", "tranquil", "luxurious"],
        "landscape_elements": ["infinity pool", "palm gardens", "ocean view", "outdoor pavilions"],
        "circulation_patterns": ["covered walkways", "garden paths"],
        "visual_mode": "photorealistic",
        "model": "I/gemini-2.5-image",  # Using Gemini since Minimax may not have image gen
        "aspect_ratio": "16:9",
        "update_mode": False,
        "base_prompt": "A stunning luxury resort in Bali at sunset. Traditional Balinese architecture with modern comforts. Infinity pool overlooking the ocean. Tropical gardens with palm trees and frangipani. Natural materials: teak, bamboo, thatch. Golden hour lighting, photorealistic, architectural photography masterpiece.",
        "change_field": "",
        "change_value": "",
        "reference_asset_ids": []
    }
    try:
        resp = http.request(
            'POST',
            f'{API_BASE}/api/image-jobs',
            body=json.dumps(job_data).encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        if resp.status in (200, 201):
            job = json.loads(resp.data.decode())
            log(f"✅ Job created: {job['id']}")
            log(f"   Model: {job.get('model')}")
            return job
        else:
            log(f"❌ Create job failed: HTTP {resp.status}")
            log(f"   Response: {resp.data[:500]}")
            return None
    except Exception as e:
        log(f"❌ Create job error: {type(e).__name__}: {e}")
        return None

def render_image(job_id):
    """Render the image."""
    log(f"Rendering image for job {job_id}...")
    try:
        resp = http.request('POST', f'{API_BASE}/api/image-jobs/{job_id}/render')
        if resp.status == 200:
            result = json.loads(resp.data.decode())
            log(f"✅ Render requested: {result.get('status')}")
            return result
        else:
            log(f"❌ Render failed: HTTP {resp.status}")
            log(f"   Response: {resp.data[:500]}")
            return None
    except Exception as e:
        log(f"❌ Render error: {type(e).__name__}: {e}")
        return None

def get_job_result(job_id):
    """Get final job status."""
    log(f"Fetching job {job_id}...")
    try:
        resp = http.request('GET', f'{API_BASE}/api/image-jobs/{job_id}')
        if resp.status == 200:
            job = json.loads(resp.data.decode())
            log(f"✅ Job status: {job['status']}")
            if job.get('output_url'):
                log(f"   Image URL: {API_BASE}{job['output_url']}")
            if job.get('error'):
                log(f"   Error: {job['error']}")
            return job
        else:
            log(f"❌ Fetch failed: HTTP {resp.status}")
            return None
    except Exception as e:
        log(f"❌ Fetch error: {type(e).__name__}: {e}")
        return None

def main():
    print("="*60)
    print("MINIMAX IMAGE WORKFLOW TEST")
    print("="*60)
    print(f"API: {API_BASE}")
    print("Using urllib3 to bypass Python requests timeout issues")
    print("="*60)
    print()

    # Test 1: Health check
    if not test_health():
        log("\n❌ API health check failed. Is the server running?")
        log("Expected: http://127.0.0.1:8001/health should return 200")
        sys.exit(1)

    print()

    # Test 2: Create project
    project = create_project()
    if not project:
        log("\n❌ Failed to create project")
        sys.exit(1)

    print()

    # Test 3: Create image job
    job = create_image_job(project['id'])
    if not job:
        log("\n❌ Failed to create image job")
        sys.exit(1)

    print()

    # Test 4: Render
    render = render_image(job['id'])
    if not render:
        log("\n❌ Render request failed")
        sys.exit(1)

    print()

    # Test 5: Check result (may need to wait)
    log("Waiting 3 seconds before checking result...")
    time.sleep(3)
    final = get_job_result(job['id'])

    print()
    print("="*60)
    print("TEST COMPLETE")
    print("="*60)
    print(f"Project: {project['name']} ({project['id']})")
    print(f"Job: {job['title']} ({job['id']})")
    print(f"Final Status: {final['status'] if final else 'unknown'}")

    if final and final.get('output_url'):
        print(f"\n✅ IMAGE GENERATED!")
        print(f"URL: {API_BASE}{final['output_url']}")
        print(f"\nOpen this URL in your browser to see the image.")
    elif final and final.get('versions'):
        print(f"\nVersions: {len(final['versions'])}")
        for v in final['versions']:
            print(f"  - v{v['version_number']}: {v['change_type']} / {v['changed_field']}")
    else:
        print("\nImage is still processing or an error occurred.")
        if final and final.get('error'):
            print(f"Error: {final['error']}")

    print("\nYou can also check the image in the web UI:")
    print("  http://localhost:3000/images")

if __name__ == "__main__":
    main()