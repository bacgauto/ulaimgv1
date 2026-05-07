# ANH NAM NGU - Proposed Tech Stack

## 1. System Overview

ANH NAM NGU should be built as a multi-service design copilot platform for architecture and landscape teams.

Core domains:
- conversation and design critique
- image generation and image editing orchestration
- board composition and export
- project memory and reusable workflows
- short video prompt orchestration

## 2. Recommended Architecture

```text
Frontend (Next.js)
API Gateway (FastAPI)
Workflow Engine (Python services)
Asset Storage (S3-compatible)
Database (PostgreSQL + pgvector)
Background Jobs (Redis + worker)
External AI Providers (OpenAI / image / video adapters)
```

## 3. Frontend

### App
- `Next.js 14+`
- `TypeScript`
- `App Router`
- `Tailwind CSS`
- `shadcn/ui` or a lean custom component layer

### Why
- Fast internal dashboard development
- Good file upload UX
- Strong support for asset browsing, board building, and chat workflows

## 4. Backend

### Core API
- `FastAPI`
- `Pydantic v2`
- `Uvicorn`

### Why
- Strong fit for Python-based AI orchestration
- Easy async APIs for uploads, jobs, and project state
- Clean schema layer for workflow payloads

## 5. Data Layer

### Database
- `PostgreSQL`
- `SQLAlchemy` or `SQLModel`
- `Alembic`

### Vector / Search
- `pgvector`

### Why
- Store projects, assets, prompts, workflow runs, board items, comments
- Support reference retrieval from prior projects

## 6. Storage

- `Cloudflare R2`, `MinIO`, or `AWS S3`

Store:
- sketches
- reference images
- generated renders
- board exports
- short video outputs

## 7. Async / Jobs

- `Redis`
- `RQ` or `Celery`

Jobs:
- image generation requests
- upscale / relight / variation jobs
- board export jobs
- video generation polling

## 8. AI Provider Layer

Use adapter-based provider clients so models can change without rewriting the app.

### Text / critique
- OpenAI Responses API

### Image generation / editing
- provider adapter layer for tools such as:
  - OpenAI image models
  - Replicate-hosted models
  - Freepik-compatible workflows if partner APIs are used later

### Video
- adapter for short-form video provider APIs
- keep Kling-like behavior as a product target, not a hard dependency

## 9. Suggested Backend Modules

```text
apps/api/app/
  main.py
  config.py
  routes/
    health.py
    projects.py
    copilot.py
    assets.py
    workflows.py
    boards.py
  services/
    llm_service.py
    image_service.py
    video_service.py
    workflow_service.py
  models/
  schemas/
```

## 10. Suggested Data Entities

- `projects`
- `project_members`
- `assets`
- `asset_versions`
- `workflow_templates`
- `workflow_runs`
- `chat_threads`
- `chat_messages`
- `image_jobs`
- `video_jobs`
- `boards`
- `board_items`
- `design_reviews`

## 11. Security / Ops

- Signed upload URLs
- Role-based project access
- Separate provider keys via environment variables
- Audit trail for generated outputs and prompts

## 12. MVP Scope

Phase 1 should include:
- project creation
- chat copilot
- asset upload metadata
- workflow template persistence
- prompt-pack generation
- simple board composition schema

Avoid building full PSD/Figma-grade editing in MVP.
