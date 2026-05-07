# Demo Database Rows and Columns

This file shows how the ULA Project Archive database is organized.

## Tables

### `projects`
One row = one archive project.

Columns:
- `id`: unique project ID
- `name`: project name
- `project_type`: resort / retreat / residential / urban / eco
- `status`: empty / collecting / review_ready
- `location`: project location
- `description`: short brief or internal note
- `design_goals`: list of project goals
- `style_keywords`: list of style tags
- `mood_keywords`: list of mood tags
- `landscape_elements`: list of landscape components
- `material_palette`: list of materials
- `circulation_patterns`: list of movement patterns
- `board_types`: list of board/document types
- `reusable_prompt_patterns`: list of prompts for later AI reuse
- `lessons_learned`: lessons captured from the project
- `tags`: general search tags
- `created_at`: created time
- `updated_at`: last update time
- `analysis_draft`: AI draft metadata JSON

Example row:

| id | name | project_type | status | location | tags |
|---|---|---|---|---|---|
| `8fc103e762cb40ab97df89c4de74310d` | `Internet Feed Test` | `retreat` | `review_ready` | `Viet Nam` | `test, sample, archive` |

### `assets`
One row = one uploaded file.

Columns:
- `id`: unique file ID
- `project_id`: parent project ID
- `filename`: original file name
- `content_type`: image/pdf type
- `size_bytes`: file size
- `created_at`: upload time
- `notes`: upload note
- `stored_path`: file path on disk

Example row:

| id | project_id | filename | content_type | notes |
|---|---|---|---|---|
| `593320ef34a7437691f6e83efa8e4a8a` | `8fc103e762cb40ab97df89c4de74310d` | `sample-brief.pdf` | `application/pdf` | `public sample` |

## How to read it

- `projects` stores the main archive record.
- `assets` stores all uploaded files linked to that project.
- lists like `tags` or `style_keywords` are stored as JSON arrays inside the row.
- `analysis_draft` stores the AI draft as JSON so it can be reviewed later.
