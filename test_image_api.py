#!/usr/bin/env python3
"""Simple test for the Vertex chat-completions image generation API."""

import json
import os
import time

import requests


base_url = os.getenv("IMAGE_API_BASE_URL") or os.getenv("LLM_API_BASE_URL") or "https://vertex-key.com/api/v1"
api_key = os.getenv("IMAGE_API_KEY") or os.getenv("LLM_API_KEY") or ""

payload = {
    "model": "enterprise/gpt-image-2-all",
    "messages": [{"role": "user", "content": "A beautiful tropical beach at sunset with palm trees"}],
}

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

print("Testing image generation API...")
print(f"Endpoint: {base_url.rstrip('/')}/chat/completions")
print(f"Model: {payload['model']}")
print(f"Prompt: {payload['messages'][0]['content']}")
print("\nSending request...")

try:
    if not api_key:
        raise RuntimeError("Set IMAGE_API_KEY or LLM_API_KEY before running this test")

    start = time.time()
    response = requests.post(
        f"{base_url.rstrip('/')}/chat/completions",
        json=payload,
        headers=headers,
        timeout=120,
    )
    elapsed = time.time() - start

    print(f"\nOK Response received in {elapsed:.1f}s")
    print(f"Status: {response.status_code}")

    if response.status_code == 200:
        result = response.json()
        print("\nOK Success!")
        print(json.dumps(result, indent=2))
    else:
        print(f"\nERROR Status: {response.status_code}")
        print(response.text)

except requests.exceptions.Timeout:
    print("\nERROR Request timed out after 120 seconds")
except requests.exceptions.RequestException as e:
    print(f"\nERROR Request failed: {e}")
except Exception as e:
    print(f"\nERROR {e}")
