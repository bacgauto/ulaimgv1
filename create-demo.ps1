$ErrorActionPreference = "Stop"

Write-Host "Creating demo image..." -ForegroundColor Green

# Create project
Write-Host "1. Creating project..." -ForegroundColor Cyan
$projectBody = @{
    name = "Demo Mountain Resort"
    project_type = "resort"
    location = "Alpine Valley"
    description = "A luxury mountain resort blending with nature"
} | ConvertTo-Json

$project = Invoke-RestMethod -Uri "http://127.0.0.1:8001/api/projects" -Method Post -Body $projectBody -ContentType "application/json"
Write-Host "   Project ID: $($project.id)" -ForegroundColor Green

# Create image job
Write-Host "`n2. Creating image job..." -ForegroundColor Cyan
$jobBody = @{
    project_id = $project.id
    title = "Alpine Resort at Golden Hour"
    project_type = "resort"
    location = "Alpine mountains"
    design_goals = @("sustainable", "luxury", "blend with nature")
    fixed_camera = "Wide-angle view of resort at sunset"
    style_keywords = @("modern alpine", "natural materials")
    material_palette = @("cedar wood", "local stone")
    mood_keywords = @("peaceful", "inspiring", "luxurious")
    landscape_elements = @("mountain backdrop", "forest", "stream", "outdoor decks")
    circulation_patterns = @("winding pathways", "covered walkways")
    visual_mode = "photorealistic"
    model = "I/gemini-2.5-image"
    aspect_ratio = "16:9"
    update_mode = $false
    base_prompt = "A stunning luxury mountain resort at golden hour. Modern cedar and stone architecture nestled in alpine peaks. Pine forest surrounds a clear mountain stream. Warm sunset light illuminates large windows. Photorealistic, architectural photography masterpiece."
    change_field = ""
    change_value = ""
    reference_asset_ids = @()
} | ConvertTo-Json

$job = Invoke-RestMethod -Uri "http://127.0.0.1:8001/api/image-jobs" -Method Post -Body $jobBody -ContentType "application/json"
Write-Host "   Job ID: $($job.id)" -ForegroundColor Green

# Render
Write-Host "`n3. Rendering image..." -ForegroundColor Cyan
$render = Invoke-RestMethod -Uri ("http://127.0.0.1:8001/api/image-jobs/{0}/render" -f $job.id) -Method Post
Write-Host "   Status: $($render.status)" -ForegroundColor Green

# Get final result
Write-Host "`n4. Checking result..." -ForegroundColor Cyan
$final = Invoke-RestMethod -Uri ("http://127.0.0.1:8001/api/image-jobs/{0}" -f $job.id) -Method Get
Write-Host "   Final status: $($final.status)" -ForegroundColor Green

Write-Host "`n==================================================" -ForegroundColor Green
Write-Host "SUCCESS!" -ForegroundColor Green
Write-Host "Project: $($project.name)" -ForegroundColor Cyan
Write-Host "Job: $($final.title)" -ForegroundColor Cyan

if ($final.output_url) {
    Write-Host "`nImage URL: http://127.0.0.1:8001$($final.output_url)" -ForegroundColor Yellow
} else {
    Write-Host "`nImage processing... Check back later" -ForegroundColor Yellow
}