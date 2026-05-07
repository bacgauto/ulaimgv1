import sys
sys.path.insert(0, 'apps/api')
from app.image_workflow import image_workflow_store

jobs = image_workflow_store.list_jobs()
for job in jobs:
    print(f"Job: {job['title']} (ID: {job['id']})")
    print(f"  Status: {job['status']}")
    print(f"  Model: {job['model']}")
    print(f"  Output URL: {job.get('output_url')}")
    print(f"  Error: {job.get('error')}")
    print()
