# Backend — ResumeJob Matcher API (FastAPI + SBERT + ONNX CPU)

Backend modular berbasis **FastAPI** yang mengekstrak 14 fitur *pairwise* (termasuk *dense embeddings* `sentence-transformers/all-MiniLM-L6-v2`) dan menjalankan inferensi regresi melalui `models/resume_job_matcher.onnx` pada CPU.

## Arsitektur Folder
* `app/main.py`: Inisialisasi FastAPI, CORS, dan `lifespan` loader model.
* `app/core/config.py`: Konfigurasi lingkungan (`pydantic-settings`).
* `app/inference/skills.py`: Pembersihan teks dan ekstraktor kamus *skill* (`KNOWN_SKILLS`).
* `app/inference/engine.py`: Pipeline `all-MiniLM-L6-v2` + `TF-IDF/SVD` + 14 fitur + `StandardScaler` + `onnxruntime` CPU + rekomendasi.
* `app/services/match_service.py`: Orkestrasi inferensi dan agregasi laporan `reports/*.json`.
* `app/api/routes/{health,match}.py`: Endpoint REST API.
* `tests/test_api.py`: 3 pengujian integrasi API nyata (`health`, `metrics`, `match`).

## Endpoints
| Method | Path | Deskripsi |
| :--- | :--- | :--- |
| `GET` | `/health` | Status model ONNX, nama champion, model embedding, dan jumlah fitur (`14`) |
| `GET` | `/api/v1/metrics` | Ringkasan metrik nyata dari `reports/*.json` |
| `POST` | `/api/v1/match` | Evaluasi CV vs Job -> `match_score`, `matched_skills`, `missing_skills`, `feature_breakdown`, `recommendations` |

## Setup, Run & Test (PowerShell)
```powershell
Set-Location "D:\porto\100 day\day 68\backend"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -v
uvicorn app.main:app --reload --port 8000
```

## Troubleshooting
* **Startup pertama lambat:** `sentence-transformers` mengunduh bobot `all-MiniLM-L6-v2` (~90 MB) satu kali ke cache lokal.
* **`InconsistentVersionWarning` sklearn:** Pastikan `scikit-learn==1.6.1` terpasang di `.venv`.
