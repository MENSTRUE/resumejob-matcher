# System Architecture

## Core Components
1. **Backend (`backend/`):** FastAPI + Uvicorn. Loads `all-MiniLM-L6-v2` (CPU), `text_featurizer.joblib`, and `resume_job_matcher.onnx` (`CPUExecutionProvider`) once at startup via `lifespan`.
2. **Frontend (`frontend/`):** React 18 + TypeScript + Vite + Tailwind CSS calling `POST /api/v1/match` and `GET /api/v1/metrics`.
3. **CLI (`scripts/match_cli.py`):** Direct invocation of `ResumeJobMatcherEngine` from the terminal.

## API Contracts
* `GET /health` -> `{status, model_loaded, champion_model, onnx_file, embedding_model, input_name, feature_count}`
* `GET /api/v1/metrics` -> Aggregated JSON from `reports/*.json`
* `POST /api/v1/match` -> Input `{cv_text, job_text, target_position, job_title, years_experience, years_required, ...}` -> Output `{match_score, match_percentage, match_band, matched_skills, missing_skills, extra_cv_skills, skill_coverage_pct, feature_breakdown, recommendations, latency_ms, model_name, disclaimer}`.
