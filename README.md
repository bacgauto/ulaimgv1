# ULA Project Archive

AI workspace for landscape architecture and resort design teams.

## Current V1

The first build is intentionally narrow:
- create archive projects from old work
- upload boards, PDFs, sketches, and references
- generate a draft structured analysis
- review project metadata as a base for later RAG

This keeps the first version focused on `archive memory`, not on a full creative suite.

## Workspace Layout

- `PRODUCT_BRIEF.vi.md`: Vietnamese-facing product brief from the architect's needs
- `TECHSTACKS.md`: proposed system architecture and technology choices
- `ROADMAP.md`: phased delivery plan
- `apps/api`: FastAPI backend for project/archive memory
- `apps/web`: Next.js frontend dashboard
- `packages/workflow-templates`: reusable workflow definitions

## API Features

Current endpoints in `apps/api/app/main.py`:
- `GET /health`
- `GET /api/profile`
- `GET /api/projects`
- `POST /api/projects`
- `GET /api/projects/{project_id}`
- `PATCH /api/projects/{project_id}`
- `POST /api/projects/{project_id}/assets`
- `POST /api/projects/{project_id}/analyze`
- `GET /api/search?query=...`

Storage is local and file-based:
- project metadata: `apps/api/data/archive.json`
- uploaded files: `apps/api/data/uploads/`

## Run Locally

### API

```bash
cd apps/api
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API-side analysis is configured through `apps/api/.env`.

Current provider format:
- base URL: `https://vertex-key.com/api/v1`
- endpoint used by the app: `POST /chat/completions`
- default model: `aws/minimax-m2.5`

Example:

```env
LLM_API_BASE_URL=https://vertex-key.com/api/v1
LLM_API_KEY=your_key_here
LLM_MODEL=aws/minimax-m2.5
```

If those values are missing, analysis falls back to a deterministic template draft.

### Web

```bash
cd apps/web
npm install
npm run dev
```

Optional frontend env:

```env
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000
```

## Next Build Step

After this archive analyzer is stable, the next logical step is:
1. human editing for structured fields
2. richer search and retrieval
3. RAG-backed design copilot on curated archive memory
