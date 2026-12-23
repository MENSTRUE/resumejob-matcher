# Deployment Guidance & Readiness

## Current Readiness
Fully verified for **local development and execution** on Windows PowerShell (Backend `:8000`, Frontend `:5173`). Docker containerization and cloud deployment remain *planned*.

## Environment Variables (`.env.example`)
* `HOST=0.0.0.0`, `PORT=8000`
* `CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173`
* `MODELS_DIR=../models`, `REPORTS_DIR=../reports`
* `EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2`
* `VITE_API_BASE_URL=http://127.0.0.1:8000`

## Pre-Production Checklist
* Restrict `CORS_ORIGINS` strictly to trusted frontend origins.
* Provision 1–2 GB RAM for CPU `all-MiniLM-L6-v2` weights and pre-download Hugging Face cache during Docker image builds.
* Enforce rate limiting and payload size caps at the reverse proxy layer (Nginx/Caddy/Cloudflare).
