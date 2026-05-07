#!/usr/bin/env python3
"""Test image generation using OpenAI SDK"""
from openai import OpenAI

client = OpenAI(
    api_key="sk-1b64ff2ed7f058026feb2b63fa7f58d011abd4cd4e5db20602da22f6b90ad887",
    base_url="https://llm.chiasegpu.vn/v1"
)

print("Generating image with OpenAI SDK...")
print("Model: gpt-image-2")
print("Prompt: A tropical beach at sunset\n")

try:
    response = client.images.generate(
        model="gpt-image-2",
        prompt="A tropical beach at sunset with palm trees",
        size="1024x1024",
        n=1
    )
    
    print("✅ Success!")
    print(f"Image URL: {response.data[0].url}")
    
except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {e}")
