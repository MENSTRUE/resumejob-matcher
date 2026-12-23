# Arsitektur Sistem

## 1. Backend (`backend/`)
* **Framework:** FastAPI + Uvicorn.
* **Lifecycle:** `lifespan` memuat `all-MiniLM-L6-v2` (CPU), `models/text_featurizer.joblib`, dan `models/resume_job_matcher.onnx` (`CPUExecutionProvider`) satu kali saat startup.
* **Endpoints:** `GET /health`, `GET /api/v1/metrics`, `POST /api/v1/match`.

## 2. Frontend (`frontend/`)
* **Stack:** React 18, TypeScript (strict), Vite, Tailwind CSS, `lucide-react`.
* **Alur Data:** `useMatcher` hook mengambil status/metrik dari backend dan mengirim form CV+Job ke `POST /api/v1/match`. Hasil ditampilkan bersama tombol **Export JSON Report**.

## 3. CLI (`scripts/match_cli.py`)
* Memanggil `ResumeJobMatcherEngine` langsung untuk penggunaan terminal atau skrip lokal tanpa server HTTP.
