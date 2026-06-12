# Project Structure

Updated: 2026-06-12

This map describes the stable web-app branch. It keeps only the runnable product surface and excludes training, evaluation, and workflow skill assets.

## Top Level

| Path | Purpose |
| --- | --- |
| backend/ | FastAPI application, planner logic, and service wrappers. |
| frontend/ | Vue 3 web client. |
| docs/images/ | Screenshots used by the root README. |
| README.md | Product overview and local setup guide. |
| PROJECT_STRUCTURE.md | This file. |
| .gitignore | Ignore rules for secrets, caches, build outputs, and removed training assets. |

## Backend

| Path | Purpose |
| --- | --- |
| backend/run.py | Local backend entry point. |
| backend/requirements.txt | Python dependencies. |
| backend/.env.example | Local environment template. |
| backend/app/api/ | FastAPI app and route modules. |
| backend/app/models/ | Pydantic schemas. |
| backend/app/agents/ | Planner agent, prompt, query builder, and feedback logic. |
| backend/app/planner/ | Planning context, POI selection, pricing, weather, rerank, and output validation. |
| backend/app/services/ | LLM, Amap MCP, Unsplash, and subprocess environment helpers. |

## Frontend

| Path | Purpose |
| --- | --- |
| frontend/src/main.ts | Vue app bootstrap and route wiring. |
| frontend/src/App.vue | Root shell. |
| frontend/src/views/Home.vue | Trip request form. |
| frontend/src/views/Result.vue | Trip result view. |
| frontend/src/services/api.ts | Backend API client. |
| frontend/src/types/ | Shared frontend types. |
| frontend/package.json | Frontend scripts and dependencies. |
| frontend/package-lock.json | Dependency lockfile. |
| frontend/vite.config.ts | Vite dev server and proxy config. |
| frontend/.env.example | Frontend environment template. |

## Runtime Notes

- Planner cache defaults to .cache/planner_context.
- .cache/, backend/.cache/, and frontend/.cache/ are ignored and may be regenerated locally.
- training/, skills/, and TODO.md are intentionally excluded from this stable branch.

## What Is Gone

The following were removed for the stable branch:

- post-training datasets and eval records
- training configs and scripts
- historical report bundles
- local Codex workflow skills
- process scratch notes
