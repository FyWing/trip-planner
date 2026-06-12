# Stable Web App Cleanup Design

Date: 2026-06-12
Branch: stable-cleanup

## Goal

Create a stable web-app branch that keeps the runnable trip planner product and removes assets that are only useful for post-training, experiment history, or local Codex workflows.

## Keep

- backend/: FastAPI app, PlannerContext logic, runtime JSON tables, API routes, and environment template.
- frontend/: Vue app, Vite config, package files, source views, and environment template.
- docs/images/: screenshots used by the root README.
- .gitignore: simplified to protect runtime secrets, local environments, caches, logs, and build outputs.
- README.md: rewritten as a stable app README.
- PROJECT_STRUCTURE.md: rewritten as a concise stable app directory map.

## Remove

- training/: training data, eval records, configs, scripts, and experiment documentation are outside this stable web-app branch.
- skills/: Codex workflow skills are developer tooling, not runtime app assets.
- TODO.md: process notes are not part of the stable branch surface.

## Behavior Preservation

No runtime backend or frontend code should be removed. The app should still build and the backend Python modules should compile after cleanup.

## Verification

- python -m compileall backend/app backend/run.py
- npm run build in frontend/
- git status --short should show only the intended cleanup edits before commit.
