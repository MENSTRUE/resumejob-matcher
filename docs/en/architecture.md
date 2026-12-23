# System Architecture

## 1. Backend (`backend/`)
* **Framework:** FastAPI + Uvicorn.
* **Lifecycle:** `lifespan` loads `all-MiniLM-L6-v2` (CPU), `models/text_featurizer.joblib`, and `models/resume_job_matcher.onnx` (`CPUExecutionProvider`) once on startup.
* **Endpoints:** `GET /health`, `GET /api/v1/metrics`, `POST /api/v1/match`.

## 2. Frontend (`frontend/`)
* **Stack:** React 18, TypeScript (strict), Vite, Tailwind CSS, `lucide-react`.
* **Data Flow:** `useMatcher` fetches health/metrics and submits CV+Job payloads to `POST /api/v1/match`. Results render with one-click **Export JSON Report**.

## 3. CLI (`scripts/match_cli.py`)
* Directly invokes `ResumeJobMatcherEngine` for terminal or local script execution without an HTTP server.
