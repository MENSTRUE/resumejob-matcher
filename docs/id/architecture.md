# Arsitektur Sistem

## Komponen Utama
1. **Backend (`backend/`):** FastAPI + Uvicorn. Pada *startup* (`lifespan`), memuat `all-MiniLM-L6-v2` (CPU), `text_featurizer.joblib`, dan `resume_job_matcher.onnx` (`CPUExecutionProvider`).
2. **Frontend (`frontend/`):** React 18 + TypeScript + Vite + Tailwind CSS. Mengirim payload JSON ke `POST /api/v1/match` dan membaca metrik nyata dari `GET /api/v1/metrics`.
3. **CLI (`scripts/match_cli.py`):** Menjalankan `ResumeJobMatcherEngine` langsung dari terminal.

## Kontrak API
* `GET /health` -> `{status, model_loaded, champion_model, onnx_file, embedding_model, input_name, feature_count}`
* `GET /api/v1/metrics` -> Gabungan JSON dari `reports/*.json`
* `POST /api/v1/match` -> Input `{cv_text, job_text, target_position, job_title, years_experience, years_required, ...}` -> Output `{match_score, match_percentage, match_band, matched_skills, missing_skills, extra_cv_skills, skill_coverage_pct, feature_breakdown, recommendations, latency_ms, model_name, disclaimer}`.
