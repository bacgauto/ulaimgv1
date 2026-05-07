#!/usr/bin/env python3
"""Test script to generate a sample image through the workflow."""

import os
import sys
import time
import requests
from datetime import datetime

API_BASE = "http://127.0.0.1:8001"

def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}")

def test_health():
    """Test the health endpoint."""
    log("Testing API health...")
    try:
        response = requests.get(f"{API_BASE}/health", timeout=5)
        if response.status_code == 200:
            log(f"✅ API is healthy: {response.json()}")
            return True
        else:
            log(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        log(f"❌ Connection error: {e}")
        return False

def create_project():
    """Create a test project."""
    log("Creating test project...")
    try:
        payload = {
            "name": "Demo Landscape Project",
            "project_type": "resort",
            "location": "Bali, Indonesia",
            "description": "A luxury resort with tropical gardens and infinity pools"
        }
        response = requests.post(f"{API_BASE}/api/projects", json=payload, timeout=10)
        if response.status_code == 200:
            project = response.json()
            log(f"✅ Created project: {project['name']} (ID: {project['id']})")
            return project
        else:
            log(f"❌ Failed to create project: {response.text}")
            return None
    except Exception as e:
        log(f"❌ Error: {e}")
        return None

def create_image_job(project_id):
    """Create an image generation job."""
    log("Creating image job...")
    try:
        payload = {
            "project_id": project_id,
            "title": "Tropical Resort Sunset",
            "project_type": "resort",
            "location": "Bali, Indonesia",
            "design_goals": ["luxury", "tropical", "sustainable"],
            "fixed_camera": "Wide-angle architectural landscape view, golden hour",
            "style_keywords": ["modern tropical", "natural materials", "open-air"],
            "material_palette": ["teak wood", "natural stone", "bamboo"],
            "mood_keywords": ["serene", "luxurious", "harmonious"],
            "landscape_elements": ["infinity pool", "palm trees", "ocean view", "garden pavilions"],
            "circulation_patterns": ["meandering pathways", "outdoor corridors"],
            "visual_mode": "photorealistic",
            "model": "enterprise/gpt-image-2-all",
            "aspect_ratio": "16:9",
            "update_mode": False,
            "base_prompt": "A luxury tropical resort at sunset in Bali. Infinity pool overlooking the ocean with palm trees framing the view. Modern open-air pavilions with teak wood and natural stone. Golden hour lighting, photorealistic, high-end architectural photography.",
            "change_field": "",
            "change_value": "",
            "reference_asset_ids": []
        }
        response = requests.post(f"{API_BASE}/api/image-jobs", json=payload, timeout=10)
        if response.status_code == 200:
            job = response.json()
            log(f"✅ Created image job: {job['title']} (ID: {job['id']})")
            log(f"   Status: {job['status']}, Model: {job['model']}")
            return job
        else:
            log(f"❌ Failed to create image job: {response.text}")
            return None
    except Exception as e:
        log(f"❌ Error: {e}")
        return None

def render_image(job_id):
    """Trigger image rendering."""
    log(f"Requesting render for job {job_id}...")
    try:
        response = requests.post(f"{API_BASE}/api/image-jobs/{job_id}/render", timeout=30)
        if response.status_code == 200:
            result = response.json()
            log(f"✅ Render completed")
            log(f"   Status: {result['status']}")
            if result.get('output_url'):
                log(f"   Output URL: {result['output_url']}")
            else:
                log(f"   Note: No output URL returned (image may be stored locally)")
            return result
        else:
            log(f"❌ Render failed: {response.text}")
            return None
    except Exception as e:
        log(f"❌ Error: {e}")
        return None

def list_jobs():
    """List all image jobs."""
    try:
        response = requests.get(f"{API_BASE}/api/image-jobs", timeout=10)
        if response.status_code == 200:
            jobs = response.json()
            log(f"Total jobs: {len(jobs)}")
            for job in jobs:
                log(f"  - {job['title']} (ID: {job['id']}, Status: {job['status']})")
            return jobs
    except Exception as e:
        log(f"Error listing jobs: {e}")
        return []

def main():
    print("=" * 60)
    print("IMAGE WORKFLOW DEMO GENERATOR")
    print("=" * 60)

    # Check health
    if not test_health():
        log("❌ API is not accessible. Please ensure the server is running.")
        sys.exit(1)

    # List existing jobs
    log("\nChecking existing image jobs...")
    existing = list_jobs()

    # Create project
    project = create_project()
    if not project:
        log("❌ Cannot proceed without a project")
        sys.exit(1)

    # Create image job
    job = create_image_job(project['id'])
    if not job:
        log("❌ Cannot proceed without an image job")
        sys.exit(1)

    # Render the image
    log("\n" + "=" * 60)
    result = render_image(job['id'])

    # Final status
    log("\n" + "=" * 60)
    log("DEMO COMPLETE")
    log("=" * 60)
    log(f"Project: {project['name']} (ID: {project['id']})")
    log(f"Image Job: {job['title']} (ID: {job['id']})")

    if result and result.get('output_url'):
        log(f"\n✅ Image generated: {result['output_url']}")
        log(f"Open in browser: {API_BASE}{result['output_url']}")
    else:
        log("\n⚠️  Render completed but no output URL returned.")
        log("The image may be stored in the local file system.")

    # Show final job list
    log("\nFinal job list:")
    list_jobs()

if __name__ == "__main__":
    main()
