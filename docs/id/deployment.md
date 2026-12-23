# Panduan Deployment & Kesiapan Produksi

## Status Kesiapan
Terverifikasi berjalan pada **lingkungan lokal Windows PowerShell** (`backend` :8000, `frontend` :5173). Kontainerisasi Docker dan *cloud deployment* masih berstatus *planned*.

## Variabel Lingkungan (`.env.example`)
* `HOST=0.0.0.0`, `PORT=8000`
* `CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173`
* `MODELS_DIR=../models`, `REPORTS_DIR=../reports`
* `EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2`
* `VITE_API_BASE_URL=http://127.0.0.1:8000`

## Pertimbangan Keamanan & Sumber Daya
* Batasi `CORS_ORIGINS` hanya pada domain frontend resmi sebelum *deploy* publik.
* Sediakan minimal 1–2 GB RAM untuk memuat `all-MiniLM-L6-v2` di CPU dan pertimbangkan *pre-download* cache Hugging Face pada *image build*.
