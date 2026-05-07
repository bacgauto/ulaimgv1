import { readFile } from 'fs/promises';

const API_BASE = 'http://127.0.0.1:8001';

async function main() {
  console.log('Creating demo image via API...\n');

  try {
    // Create project
    console.log('1. Creating project...');
    const projectRes = await fetch(`${API_BASE}/api/projects`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: 'Demo Mountain Resort',
        project_type: 'resort',
        location: 'Alpine Valley',
        description: 'A luxury mountain resort blending with nature'
      })
    });

    if (!projectRes.ok) throw new Error(`Project failed: ${await projectRes.text()}`);
    const project = await projectRes.json();
    console.log(`   Project ID: ${project.id}`);

    // Create image job
    console.log('\n2. Creating image job...');
    const jobRes = await fetch(`${API_BASE}/api/image-jobs`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        project_id: project.id,
        title: 'Alpine Resort at Golden Hour',
        project_type: 'resort',
        location: 'Alpine mountains',
        design_goals: ['sustainable', 'luxury', 'blend with nature'],
        fixed_camera: 'Wide-angle view of resort at sunset',
        style_keywords: ['modern alpine', 'natural materials'],
        material_palette: ['cedar wood', 'local stone'],
        mood_keywords: ['serene', 'luxurious'],
        landscape_elements: ['mountain backdrop', 'forest', 'stream'],
        circulation_patterns: ['winding paths'],
        visual_mode: 'photorealistic',
        model: 'I/gemini-2.5-image',
        aspect_ratio: '16:9',
        base_prompt: 'A stunning luxury mountain resort at golden hour. Modern cedar and stone architecture nestled in alpine peaks. Pine forest surrounds a clear mountain stream. Warm sunset light illuminates large windows. Photorealistic, architectural photography masterpiece.',
        change_field: '',
        change_value: '',
        reference_asset_ids: []
      })
    });

    if (!jobRes.ok) throw new Error(`Job failed: ${await jobRes.text()}`);
    const job = await jobRes.json();
    console.log(`   Job ID: ${job.id}`);

    // Render
    console.log('\n3. Rendering image...');
    const renderRes = await fetch(`${API_BASE}/api/image-jobs/${job.id}/render`, { method: 'POST' });
    if (!renderRes.ok) throw new Error(`Render failed: ${await renderRes.text()}`);
    const result = await renderRes.json();
    console.log(`   Status: ${result.status}`);

    // Get final result
    console.log('\n4. Checking result...');
    const finalRes = await fetch(`${API_BASE}/api/image-jobs/${job.id}`);
    if (!finalRes.ok) throw new Error(`Fetch failed: ${await finalRes.text()}`);
    const final = await finalRes.json();

    console.log('\n' + '='.repeat(50));
    console.log('SUCCESS!');
    console.log(`Project: ${project.name}`);
    console.log(`Job: ${final.title}`);
    console.log(`Status: ${final.status}`);
    if (final.output_url) {
      console.log(`\nImage URL: ${API_BASE}${final.output_url}`);
    } else {
      console.log('\nImage processing... no URL yet');
    }

  } catch (error) {
    console.error('\nERROR:', error.message);
    process.exit(1);
  }
}

main();