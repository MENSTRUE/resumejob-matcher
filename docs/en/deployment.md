# Deployment Guidance & Readiness

## Current Readiness
Verified on **local Windows PowerShell** (`backend` :8000, `frontend` :5173). Dockerization and cloud deployment remain *planned*.

## Environment Variables (`.env.example`)
* `HOST=0.0.0.0`, `PORT=8000`
* `CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173`
* `MODELS_DIR=../models`, `REPORTS_DIR=../reports`
* `EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2`
* `VITE_API_BASE_URL=http://127.0.0.1:8000`

## Security & Resource Notes
* Restrict `CORS_ORIGINS` to trusted frontend domains before public deployment.
* Allocate 1–2 GB RAM for CPU `all-MiniLM-L6-v2` weights and pre-cache Hugging Face weights during container builds.
