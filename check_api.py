import requests
job_id = '8ed2eebf7de14b9b93fa7e1bd1e9ff8e'  # From earlier output
job = requests.get(f'http://127.0.0.1:8001/api/image-jobs/{job_id}', timeout=10).json()
print('Job details:')
print(f"  Title: {job['title']}")
print(f"  Status: {job['status']}")
print(f"  Model: {job['model']}")
print(f"  Error: {job.get('error')}")
print(f"  Output URL: {job.get('output_url')}")
print(f"  Prompt snippet: {job.get('prompt', '')[:200]}...")
