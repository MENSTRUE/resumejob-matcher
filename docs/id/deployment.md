# Panduan Deployment & Kesiapan Produksi

## Status Kesiapan
Saat ini terverifikasi penuh untuk **pengembangan dan pemakaian lokal** (Windows PowerShell: Backend `:8000`, Frontend `:5173`). Kontainerisasi Docker dan *cloud deployment* masih berstatus *planned*.

## Variabel Lingkungan (`.env.example`)
* `HOST=0.0.0.0`, `PORT=8000`
* `CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173`
* `MODELS_DIR=../models`, `REPORTS_DIR=../reports`
* `EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2`
* `VITE_API_BASE_URL=http://127.0.0.1:8000`

## Checklist Sebelum Deployment Publik
* Batasi `CORS_ORIGINS` hanya ke domain frontend resmi.
* Sediakan minimal 1–2 GB RAM untuk memuat `all-MiniLM-L6-v2` pada CPU dan lakukan *pre-download* cache Hugging Face saat *image build* Docker.
* Tambahkan *rate limiting* dan batas ukuran request pada reverse proxy (Nginx/Caddy/Cloudflare).
