# HelloAgents Trip Planner

A stable web app for generating structured multi-day travel plans. The app combines a FastAPI backend, a Vue 3 frontend, Amap data, budget hints, weather, POI candidates, and an OpenAI-compatible LLM service.

This branch is intentionally focused on the runnable product. Post-training data, eval records, model configs, experiment reports, and local Codex workflow skills are not part of this stable app surface.

## Features

- Multi-day trip planning from destination, dates, travelers, budget, transport, lodging, and preferences.
- Structured planning context with attractions, hotels, restaurants, weather, ticket prices, and budget hints.
- FastAPI API with health checks, POI lookup, weather lookup, route lookup, photo lookup, and trip planning endpoints.
- Vue 3 + TypeScript frontend with form-based trip requests, route map display, image export, and PDF export.
- Local runtime caches for Amap context queries, kept out of Git.

## Preview

Request form:

![Trip request form](docs/images/trip-request.png)

Trip result:

![Trip plan result](docs/images/trip-plan-result.png)

## Tech Stack

Backend:

- FastAPI
- HelloAgents SimpleAgent
- OpenAI-compatible LLM service
- Amap HTTP API and optional Amap MCP routes
- Pydantic schemas

Frontend:

- Vue 3
- TypeScript
- Vite
- Ant Design Vue
- Amap Web JS API
- html2canvas and jsPDF export

## Project Layout

    helloagents-trip-planner/
    +-- backend/                 FastAPI app and planner runtime logic
    |   +-- app/
    |   |   +-- agents/           Planner agent, prompts, query builder, feedback
    |   |   +-- api/              FastAPI app and route modules
    |   |   +-- models/           Trip request and trip plan schemas
    |   |   +-- planner/          Context, POI, pricing, weather, rerank, validation
    |   |   +-- services/         LLM, Amap MCP, Unsplash, subprocess env helpers
    |   +-- .env.example
    |   +-- requirements.txt
    |   +-- run.py
    +-- frontend/                Vue 3 web client
    |   +-- src/
    |   |   +-- services/
    |   |   +-- types/
    |   |   +-- views/
    |   +-- .env.example
    |   +-- package.json
    |   +-- vite.config.ts
    +-- docs/images/             README screenshots
    +-- .gitignore
    +-- PROJECT_STRUCTURE.md
    +-- README.md

## Requirements

- Python 3.11
- Node.js 22 or compatible
- Amap API key
- OpenAI-compatible LLM API key
- Optional Unsplash API key for POI photos

## Backend Setup

    cd backend
    python -m venv .venv
    .venv\\Scripts\\Activate.ps1
    pip install -r requirements.txt
    Copy-Item .env.example .env

Edit backend/.env and set at least:

    AMAP_API_KEY=your_amap_api_key
    LLM_MODEL_ID=your_model_name
    LLM_API_KEY=your_llm_api_key
    LLM_BASE_URL=your_openai_compatible_base_url

Start the backend:

    python run.py

Default URLs:

- API: http://localhost:7000
- Swagger: http://localhost:7000/docs
- Health: http://localhost:7000/health

## Frontend Setup

    cd frontend
    npm ci
    Copy-Item .env.example .env

Edit frontend/.env:

    VITE_API_BASE_URL=
    VITE_AMAP_WEB_KEY=your_amap_web_key
    VITE_AMAP_WEB_JS_KEY=your_amap_web_js_key

When VITE_API_BASE_URL is empty, Vite proxies /api and /health to http://localhost:7000 during local development.

Start the frontend:

    npm run dev -- --host 0.0.0.0 --port 5173

Default URL:

- Web: http://localhost:5173

## API Overview

- POST /api/trip/plan: generate a trip plan
- GET /api/trip/health: check planner service health
- GET /api/map/poi: search POIs
- GET /api/map/weather: query weather
- POST /api/map/route: query routes
- GET /api/poi/detail/{poi_id}: get POI details
- GET /api/poi/photo: get a POI photo

## Runtime Data

The app keeps regenerated caches under .cache/ by default. These files are ignored by Git and can be deleted safely when you want fresh Amap context queries.

## Security

Do not commit real API keys or environment files. Environment files, local virtual environments, node_modules, build outputs, logs, caches, training artifacts, and model files are ignored.

## License

CC BY-NC-SA 4.0

## Acknowledgements

- HelloAgents: https://github.com/datawhalechina/Hello-Agents
- Amap Open Platform: https://lbs.amap.com/
- amap-mcp-server: https://github.com/sugarforever/amap-mcp-server
