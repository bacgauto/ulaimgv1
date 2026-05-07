#!/usr/bin/env python3
"""Test script to verify LLM connectivity and functionality."""

import os
import sys
import requests

API_BASE = "http://127.0.0.1:8001"

def test_health():
    """Test the health endpoint."""
    print("Testing health endpoint...")
    try:
= requests.get(f"{API_BASE}/health", timeout=10)        response 
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_project_profile():
    """Test the profile endpoint."""
    print("\nTesting profile endpoint...")
    try:
        response = requests.get(f"{API_BASE}/api/profile", timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_create_project():
    """Create a test project."""
    print("\nCreating test project...")
    try:
        payload = {
            "name": "Test Project - LLM Demo",
            "project_type": "resort",
            "location": "Test Location",
            "description": "A test project to verify LLM analysis functionality"
        }
        response = requests.post(f"{API_BASE}/api/projects", json=payload, timeout=30)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            project = response.json()
            print(f"Created project ID: {project['id']}")
            return project
        else:
            print(f"Error: {response.text}")
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def test_analyze_project(project_id):
    """Trigger LLM analysis on a project."""
    print(f"\nTriggering LLM analysis for project {project_id}...")
    try:
        response = requests.post(f"{API_BASE}/api/projects/{project_id}/analyze", timeout=60)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"\nAnalysis results:")
            print(f"  Project type: {result.get('project_type')}")
            print(f"  Style keywords: {result.get('style_keywords', [])}")
            print(f"  Mood keywords: {result.get('mood_keywords', [])}")
            print(f"  Landscape elements: {result.get('landscape_elements', [])}")
            print(f"  Analysis draft: {result.get('analysis_draft')}")
            return True
        else:
            print(f"Error: {response.text}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    print("=" * 50)
    print("LLM API TEST SCRIPT")
    print(f"Testing against: {API_BASE}")
    print("=" * 50)

    # Test health
    if not test_health():
        print("\n❌ Health check failed - API may not be running")
        sys.exit(1)

    # Test profile
    test_project_profile()

    # Create project and test analysis
    project = test_create_project()
    if project:
        print("\n" + "=" * 50)
        success = test_analyze_project(project["id"])
        if success:
            print("\n✅ LLM test successful!")
        else:
            print("\n❌ LLM analysis failed")
    else:
        print("\n❌ Could not create test project")

if __name__ == "__main__":
    main()