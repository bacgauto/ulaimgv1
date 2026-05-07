#!/usr/bin/env python3
"""Create a demo image through the API - direct execution."""

import requests
import sys

API_BASE = "http://127.0.0.1:8001"

def main():
    print("Creating demo image...")

    # Step 1: Create project
    print("1. Creating project...")
    project_data = {
        "name": "Demo Project",
        "project_type": "resort",
        "location": "Mountain Paradise",
        "description": "A serene mountain resort with modern architecture"
    }
    r = requests.post(f"{API_BASE}/api/projects", json=project_data, timeout=30)
    if r.status_code != 200:
        print(f"Failed: {r.text}")
        sys.exit(1)
    project = r.json()
    print(f"   Project created: {project['id']}")

    # Step 2: Create image job
    print("2. Creating image job...")
    job_data = {
        "project_id": project['id'],
        "title": "Mountain Resort at Dusk",
        "project_type": "resort",
        "location": "Alpine mountains",
        "design_goals": ["sustainable", "luxury", "blend with nature"],
        "fixed_camera": "Wide shot of mountain resort at golden hour",
        "style_keywords": ["modern alpine", "natural wood", "large windows"],
        "material_palette": ["cedar wood", "local stone", "glass"],
        "mood_keywords": ["peaceful", "inspiring", "luxurious"],
        "landscape_elements": ["mountain backdrop", "forest", "stream", "outdoor decks"],
        "circulation_patterns": ["winding pathways", "covered walkways"],
        "visual_mode": "photorealistic",
        "model": "I/gemini-2.5-image",
        "aspect_ratio": "16:9",
        "update_mode": False,
        "base_prompt": "A stunning luxury mountain resort at dusk. Modern wooden architecture with floor-to-ceiling windows reflecting the sunset. The resort is nestled in alpine mountains with pine forests. A clear stream flows beside the building. Warm interior lights glow from within. Golden hour lighting, photorealistic, architectural photography.",
        "change_field": "",
        "change_value": "",
        "reference_asset_ids": []
    }
    r = requests.post(f"{API_BASE}/api/image-jobs", json=job_data, timeout=30)
    if r.status_code != 200:
        print(f"Failed: {r.text}")
        sys.exit(1)
    job = r.json()
    print(f"   Job created: {job['id']}")

    # Step 3: Render
    print("3. Rendering image...")
    r = requests.post(f"{API_BASE}/api/image-jobs/{job['id']}/render", timeout=120)
    if r.status_code != 200:
        print(f"Failed: {r.text}")
        sys.exit(1)
    result = r.json()
    print(f"   Status: {result['status']}")

    # Step 4: Check result
    print("4. Checking result...")
    r = requests.get(f"{API_BASE}/api/image-jobs/{job['id']}", timeout=30)
    if r.status_code == 200:
        final = r.json()
        print(f"\n{'='*50}")
        print("SUCCESS!")
        print(f"Job: {final['title']}")
        print(f"Status: {final['status']}")
        if final.get('output_url'):
            print(f"Image URL: {API_BASE}{final['output_url']}")
        else:
            print("Image processing... check back later")
    else:
        print(f"Failed to get job: {r.text}")

if __name__ == "__main__":
    main()