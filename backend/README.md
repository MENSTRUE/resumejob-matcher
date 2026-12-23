# Backend — ResumeJob Matcher API (FastAPI + SBERT + ONNX CPU)

Backend modular berbasis **FastAPI** yang mengekstrak 14 fitur *pairwise* (termasuk *dense embeddings* `sentence-transformers/all-MiniLM-L6-v2`) dan menjalankan inferensi regresi melalui `models/resume_job_matcher.onnx` pada CPU.

## Arsitektur Modular
* `app/main.py`: Inisialisasi FastAPI, middleware CORS, dan `lifespan` model loader (memuat model satu kali saat startup).
* `app/core/config.py`: Konfigurasi berbasis `pydantic-settings` membaca `.env`.
* `app/schemas/match.py`: Skema validasi Pydantic v2 (`MatchRequest`, `MatchResponse`, `HealthResponse`).
* `app/inference/skills.py`: Pembersihan teks (`clean_text`) dan ekstraktor kamus *skill* (`KNOWN_SKILLS`, boundary-safe regex untuk `c++`, `c#`, `node.js`, `ci/cd`).
* `app/inference/engine.py`: `ResumeJobMatcherEngine` — menghitung 14 fitur *pairwise*, menerapkan `StandardScaler`, memanggil `onnxruntime.InferenceSession` (`CPUExecutionProvider`), menentukan `match_band`, dan menyusun rekomendasi penyesuaian CV.
* `app/services/match_service.py`: Layer orkestrasi inferensi dan pembacaan laporan nyata dari `reports/*.json`.
* `app/api/routes/{health,match}.py`: Definisi REST endpoints.
* `tests/test_api.py`: Pengujian integrasi API terhadap model ONNX & SBERT nyata.

## Kontrak Endpoint REST API
| Method | Endpoint | Input / Output |
| :--- | :--- | :--- |
| `GET` | `/health` | Mengembalikan `{status, model_loaded, champion_model, onnx_file, embedding_model, input_name, feature_count}` |
| `GET` | `/api/v1/metrics` | Mengembalikan gabungan JSON nyata dari `reports/{test_metrics,validation_selection,onnx_validation,dataset_audit,leakage_audit}.json` |
| `POST` | `/api/v1/match` | Input: `MatchRequest` (`cv_text`, `job_text` min 10 karakter + profil opsional). Output: `MatchResponse` (`match_score`, `match_percentage`, `match_band`, `matched_skills`, `missing_skills`, `extra_cv_skills`, `skill_coverage_pct`, `feature_breakdown`, `recommendations`, `latency_ms`, `model_name`, `disclaimer`). |

## Keamanan & Validasi
* Input dibatasi panjangnya (`cv_text` & `job_text`: `10–20.000` karakter; `years_experience` & `years_required`: `0–40`). String kosong/whitespace ditolak dengan HTTP `422`.
* Tidak ada penyimpanan data CV ke database atau log persisten.

## Setup, Pengujian & Menjalankan (PowerShell)
```powershell
Set-Location "D:\porto\100 day\day 68\backend"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -v
uvicorn app.main:app --reload --port 8000
```

## Troubleshooting
* **Startup pertama membutuhkan waktu:** `sentence-transformers` mengunduh bobot `all-MiniLM-L6-v2` (~90 MB) satu kali ke cache lokal.
* **`InconsistentVersionWarning` sklearn:** Pastikan `scikit-learn==1.6.1` terpasang di `.venv`.
