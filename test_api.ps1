$response = Invoke-RestMethod -Uri "http://127.0.0.1:8001/health" -Method Get
Write-Host "Health check: $($response | ConvertTo-Json)"

$projectData = @{
    name = "Demo Project"
    project_type = "resort"
    location = "Test Location"
    description = "Test description"
} | ConvertTo-Json

$project = Invoke-RestMethod -Uri "http://127.0.0.1:8001/api/projects" -Method Post -Body $projectData -ContentType "application/json"
Write-Host "Project created: $($project.id)"

$jobData = @{
    project_id = $project.id
    title = "Demo Image"
    project_type = "resort"
    location = "Mountain"
    design_goals = @("luxury")
    fixed_camera = "Wide shot"
    style_keywords = @("modern")
    material_palette = @("wood")
    mood_keywords = @("peaceful")
    landscape_elements = @("mountains")
    circulation_patterns = @("paths")
    visual_mode = "photorealistic"
    model = "I/gemini-2.5-image"
    aspect_ratio = "16:9"
    update_mode = $false
    base_prompt = "A luxury mountain resort at sunset with modern architecture"
    change_field = ""
    change_value = ""
    reference_asset_ids = @()
} | ConvertTo-Json

$job = Invoke-RestMethod -Uri "http://127.0.0.1:8001/api/image-jobs" -Method Post -Body $jobData -ContentType "application/json"
Write-Host "Job created: $($job.id)"

$render = Invoke-RestMethod -Uri "http://127.0.0.1:8001/api/image-jobs/$($job.id)/render" -Method Post
Write-Host "Render status: $($render.status)"
Write-Host "Output: $($render.output_url)"