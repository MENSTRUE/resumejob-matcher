# ResumeJob Matcher Studio v2 — Day 68/100

[![Day](https://img.shields.io/badge/100%20Days%20of%20Projects-Day%2068-38bdf8?style=flat-square)](#)
[![Champion](https://img.shields.io/badge/Champion-GBR%20ONNX%20CPU-10b981?style=flat-square)](models/README.md)
[![Held-Out R2](https://img.shields.io/badge/Held--Out%20R2-0.6924-38bdf8?style=flat-square)](reports/README.md)
[![ONNX Latency](https://img.shields.io/badge/ONNX%20CPU%20Median-0.0129%20ms-f59e0b?style=flat-square)](reports/README.md)
[![Tests](https://img.shields.io/badge/Backend%20Pytest-3%2F3%20Passed-10b981?style=flat-square)](backend/README.md)
[![License](https://img.shields.io/badge/License-MIT-slate?style=flat-square)](LICENSE)

> **Dokumentasi Bilingual:** [🇮🇩 Dokumentasi Lengkap (ID)](docs/id/README.md) · [🇬🇧 Full Documentation (EN)](docs/en/README.md) · [🤖 Aturan Agent (`AGENTS.md`)](AGENTS.md)

---

## 1. Ringkasan Eksekutif & Masalah Nyata

Pelamar kerja sering kesulitan mengukur seberapa cocok CV mereka dengan deskripsi lowongan (*job description*) serta kata kunci keahlian apa saja yang belum tercantum. **ResumeJob Matcher Studio v2 (Day 68/100)** adalah alat bantu *self-check* pelamar yang menggabungkan **Dense Sentence Embeddings (`sentence-transformers/all-MiniLM-L6-v2`)**, **TF-IDF + TruncatedSVD**, **analisis *skill overlap* & *missing keywords***, serta **fitur profil terstruktur** ke dalam **Gradient Boosting Regressor yang diekspor ke ONNX CPU (`0.0129 ms` median)** untuk menghasilkan skor kecocokan (`0–100%`) dan rekomendasi penyelarasan CV.

> **Batasan Utama (Non-Goal):** Sistem ini dirancang sebagai **alat bantu pelamar untuk memetakan gap CV vs deskripsi pekerjaan — BUKAN sistem keputusan *hiring* otomatis**.

### Target Pengguna & Use Case
* **Pelamar Kerja & Fresh Graduate:** Mengecek kecocokan CV terhadap lowongan target dan mengidentifikasi *missing keywords* sebelum melamar.
* **Career Coach / Mentor:** Memberikan evaluasi terukur mengenai gap pengalaman, pendidikan, dan kecocokan semantik profil.
* **ML Engineer / Peneliti:** Referensi pipeline *pairwise regression* berbasis *group split zero-leakage* (`candidate_id`) dengan ekspor ONNX CPU.

---

## 2. Before — Now — Next

| Fase | Status Aktual |
| :--- | :--- |
| **Before** | Evaluasi kecocokan CV terhadap lowongan dilakukan manual dan subjektif; versi awal hanya mengandalkan kemiripan leksikal tanpa *dense semantic embeddings* maupun fitur profil terstruktur. |
| **Now (Verified)** | Dataset 24.000 pasangan CV–Job diaudit dengan *Group Split* `candidate_id` (`0` overlap lintas split); champion `gbr_regressor` diekspor ke `resume_job_matcher.onnx` (IR=10, Opset=17, *max diff* `5.96e-8`, `0.0129 ms`); Held-Out Test mencapai **R² `0.6924`**, **Spearman `0.8106`**, **RMSE `0.0203`**; Backend FastAPI (`pytest` 3/3 PASSED), Frontend React/TS/Tailwind (`npm run build` PASSED & diuji lokal `:5173`), serta CLI `scripts/match_cli.py` tersedia. |
| **Next (Planned)** | Dukungan unggah file PDF/DOCX CV langsung, perluasan kamus *skill* multi-domain (non-IT), ekspor encoder `all-MiniLM-L6-v2` ke ONNX terkuantisasi untuk mempercepat latensi *end-to-end*, dan *deployment* kontainer Docker. |

---

## 3. Status Implementasi & Kematangan Fitur

| Komponen / Fitur | Status | Bukti Verifikasi |
| :--- | :---: | :--- |
| Notebook Eksperimen Kaggle (`notebooks/day68_resumejob_matcher.ipynb`) | ✅ Implemented & Verified | Dieksekusi penuh (GPU CUDA), menghasilkan 22 artefak teraudit |
| Audit Zero-Leakage (`candidate_id` Group Split) | ✅ Implemented & Verified | `reports/leakage_audit.json` (`cross_split_candidate_overlap: 0`) |
| Ekspor ONNX CPU (`models/resume_job_matcher.onnx`) | ✅ Implemented & Verified | `reports/onnx_validation.json` (`passed: true`, `0.0129 ms`) |
| Backend FastAPI (`/health`, `/api/v1/metrics`, `/api/v1/match`) | ✅ Implemented & Verified | `python -m pytest -v` -> `3 passed` (`scikit-learn==1.6.1`) |
| Frontend Studio (Input CV/Job, Presets, Skill Gap, Export JSON) | ✅ Implemented & Verified | `npm run build` (`tsc && vite build`, `2.03s`) + uji lokal `:5173` |
| CLI Matcher (`scripts/match_cli.py`) | ✅ Implemented | Siap dijalankan lokal; belum diuji dalam pipeline CI |
| Screenshot Aplikasi di `assets/screenshots/` | ⏳ Belum Diarsipkan | Aplikasi sudah berjalan lokal; file screenshot belum di-commit ke Git |
| Cloud Deployment & Docker | ⏳ Planned | Panduan kesiapan tersedia di [docs/id/deployment.md](docs/id/deployment.md) |

---

## 4. Arsitektur Sistem & Alur Inferensi

```mermaid
flowchart LR
  U[Pelamar / Browser UI / CLI] -->|HTTP JSON| API[FastAPI Backend :8000]
  API --> EMB[all-MiniLM-L6-v2 CPU: CV, Job, Title Embeddings]
  API --> LEX[TF-IDF 15k + SVD 128 + Skill Lexicon Extractor]
  API --> PROF[Profile Gap: Exp Gap/Ratio, Edu Overlap, Category Match]
  EMB --> FEAT[14 Pairwise Features + StandardScaler]
  LEX --> FEAT
  PROF --> FEAT
  FEAT --> ONNX[ONNX Runtime CPU: resume_job_matcher.onnx]
  ONNX -->|Match Score + Skill Gap + Recommendations| U
```

* **Latensi:** Regressor ONNX CPU saja membutuhkan median **`0.0129 ms`**. Inferensi *end-to-end* pada API (termasuk encoding `all-MiniLM-L6-v2` pada CPU untuk 4 teks) terukur sekitar **`~204 ms`** pada pengujian lokal.

---

## 5. Sumber Dataset, Provenance & Audit

Folder `datasets/` **sengaja tidak disimpan di Git** sesuai *Fixed Standard*. Data berasal dari 2 sumber publik Hugging Face yang dibundel di Kaggle (`/kaggle/input/datasets/loliwibu/day-68-dataset/day68_resumejob_matcher`):

| File di Kaggle | Sumber Hulu Asli (URL) | Peran dalam Eksperimen | Lisensi Hulu |
| :--- | :--- | :--- | :--- |
| `cv.csv`, `job.csv`, `matches.csv` | [nonameee12233/job-resume-matching](https://huggingface.co/datasets/nonameee12233/job-resume-matching) | Korpus utama: 24.000 pasangan CV–Job dengan target `final_score` & fitur terstruktur | Periksa kartu HF *(belum diverifikasi untuk komersial)* |
| `resume_score_details.jsonl` | [ThanuraRukshan/resume-score-details](https://huggingface.co/datasets/ThanuraRukshan/resume-score-details) | Diaudit di `reports/auxiliary_sources_audit.json` (tidak dipakai pada split regresi utama) | Periksa kartu HF *(belum diverifikasi untuk komersial)* |

### Distribusi Split & Audit Zero-Leakage
* **Strategi Split:** `GroupShuffleSplit` berdasarkan `candidate_id` (70% train / 15% val / 15% test) sehingga **tidak ada kandidat yang muncul di lebih dari satu split (`cross_split_candidate_overlap = 0`)**.
* **Pencegahan Kebocoran Fitur:** `TfidfVectorizer` (15.000 fitur), `TruncatedSVD` (128 komponen), dan `StandardScaler` di-`fit` **hanya pada split `train`**.

| Split | Jumlah Pasangan | Kandidat Unik | Mean `final_score` | Std `final_score` |
| :--- | ---: | ---: | ---: | ---: |
| `train` | 16.682 | 5.683 | 0.5858 | 0.0355 |
| `val` | 3.735 | 1.218 | 0.5849 | 0.0373 |
| `test` (Held-Out) | 3.583 | 1.218 | 0.5854 | 0.0366 |
| **Total** | **24.000** | **8.119** | **0.5856** | — |

![Dataset Overview](assets/plots/01_dataset_overview.png)
*Gambar 1: Distribusi target `final_score` per split dan distribusi `label_strength` (dari `assets/plots/01_dataset_overview.png`).*

---

## 6. Metodologi, Seleksi Champion & Evaluasi Held-Out

### 14 Fitur Pairwise
1. **Semantik Dense:** `sbert_cosine` (CV vs Job), `title_sbert_cosine` (Target Position vs Job Title).
2. **Leksikal & Laten:** `tfidf_cosine`, `svd_cosine`, `word_jaccard`, `length_ratio`.
3. **Skill Gap:** `skill_coverage`, `skill_jaccard`, `matched_skills_log`, `missing_skills_log`.
4. **Profil Terstruktur:** `category_match`, `exp_gap`, `exp_ratio`, `edu_overlap`.

### Perbandingan Validasi (Seleksi Champion — `n = 3.735`)
Champion dipilih **murni pada split `val`** berdasarkan **Validation RMSE terendah** (*tie-breaker*: R² tertinggi), hanya dari model *trainable*:

| Model | Trainable | Val RMSE ↓ | Val MAE ↓ | Val R² ↑ | Val Spearman ↑ | Val Pearson ↑ | Status |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | :---: |
| **`gbr_regressor`** | Ya | **0.021625** | **0.015442** | **0.663455** | **0.805160** | **0.817366** | 🏆 **Champion** |
| `pytorch_mlp` | Ya | 0.025000 | 0.018775 | 0.550227 | 0.715579 | 0.742401 | Pembanding |
| `ridge_regressor` | Ya | 0.027959 | 0.021564 | 0.437442 | 0.626232 | 0.661920 | Pembanding |
| `baseline_mean` | Tidak | 0.037287 | 0.028371 | -0.000549 | 0.000000 | 0.000000 | Baseline |

![Learning Curves & Validation Comparison](assets/plots/02_learning_curves.png)
*Gambar 2: Kurva Validation RMSE PyTorch MLP dan perbandingan Validation RMSE antar-model (lebih rendah lebih baik).*

### Evaluasi Final Held-Out Test (`n = 3.583` pasangan, `1.218` kandidat)
Champion `gbr_regressor` dievaluasi **satu kali** pada held-out test set:
* **RMSE:** `0.0203` (95% Bootstrap CI: `0.0194 – 0.0211`)
* **MAE:** `0.0147`
* **R²:** `0.6924`
* **Spearman Correlation:** `0.8106`
* **Pearson Correlation:** `0.8344`

![Test Evaluation](assets/plots/03_test_evaluation.png)
*Gambar 3: Scatter Actual vs Predicted dan distribusi residual pada held-out test set (`assets/plots/03_test_evaluation.png`).*

> **Interpretasi Jujur:** Nilai R² (`0.6924`) dan Spearman (`0.8106`) menunjukkan peringkat kecocokan antar-pasangan CV–Job cukup kuat, namun rentang skor target pada dataset hulu relatif sempit (mean `0.5854`, std `0.0366`). Oleh karena itu, angka persentase skor harus dibaca **bersamaan dengan daftar *matched skills* dan *missing keywords***, bukan sebagai skor kelulusan absolut.

---

## 7. Struktur Repository Aktual

```text
resumejob-matcher/
├── README.md                                  # Dokumentasi utama (file ini)
├── AGENTS.md                                  # Aturan operasional coding agent
├── LICENSE                                    # Lisensi MIT
├── .gitignore
├── .env.example
├── notebooks/
│   ├── README.md
│   └── day68_resumejob_matcher.ipynb          # Notebook eksperimen Kaggle asli
├── models/                                    # ONNX, joblib featurizer/GBR/Ridge, PyTorch pt, metadata
├── reports/                                   # JSON/CSV audit, metrik, error analysis, SHA-256 manifest
├── assets/
│   ├── plots/                                 # 01_dataset_overview.png, 02_learning_curves.png, 03_test_evaluation.png
│   ├── diagrams/                              # inference_pipeline.mmd
│   ├── screenshots/                           # (Siap diisi screenshot lokal)
│   └── examples/
├── backend/                                   # FastAPI modular + SBERT + ONNX CPU + pytest
├── frontend/                                  # React + TypeScript + Vite + Tailwind CSS
├── docs/
│   ├── README.md                              # Indeks navigasi bilingual
│   ├── id/                                    # 11 dokumen teknis Bahasa Indonesia
│   └── en/                                    # 11 dokumen teknis Bahasa Inggris
└── scripts/
    ├── README.md
    └── match_cli.py                           # CLI matcher lokal
```

---

## 8. Instalasi, Menjalankan & Pengujian (Windows PowerShell)

### Prasyarat
* Python `3.11+` (`scikit-learn==1.6.1` wajib dipin agar cocok dengan `models/text_featurizer.joblib`)
* Node.js `18+` & `npm`
* Koneksi internet saat pertama kali menjalankan backend (untuk mengunduh bobot `sentence-transformers/all-MiniLM-L6-v2` ~90 MB ke cache lokal)

### 1. Setup & Uji Backend
```powershell
Set-Location "D:\porto\100 day\day 68\backend"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -v
```

### 2. Jalankan Backend API (`http://127.0.0.1:8000`)
```powershell
Set-Location "D:\porto\100 day\day 68\backend"
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000
```

### 3. Setup, Build & Jalankan Frontend (`http://localhost:5173`)
```powershell
Set-Location "D:\porto\100 day\day 68\frontend"
npm install
npm run build
npm run dev
```

### 4. Uji CLI Tanpa Menjalankan Server
```powershell
Set-Location "D:\porto\100 day\day 68"
.\backend\.venv\Scripts\python.exe scripts\match_cli.py --cv "ML Engineer skilled in Python, PyTorch, ONNX, FastAPI, Docker" --job "Hiring ML Engineer with Python, PyTorch, ONNX, Kubernetes"
```

---

## 9. Batasan Klaim, Keamanan & Pemulihan (Disaster Recovery)

* **Prototipe Riset & Etika:** Alat ini hanya membantu pelamar mengecek kecocokan teks CV dan *keyword* lowongan. Tidak boleh digunakan untuk seleksi atau penolakan kandidat secara otomatis.
* **Privasi Data:** Teks CV dan deskripsi pekerjaan diproses di memori lokal dan tidak disimpan ke database maupun dikirim ke API pihak ketiga.
* **Backup & Disaster Recovery:** Seluruh 21 artefak diverifikasi melalui `reports/artifact_manifest.json` (SHA-256). Jika artefak hilang, jalankan ulang `notebooks/day68_resumejob_matcher.ipynb` dengan `SEED=42` menggunakan dataset publik pada Bagian 5. Detail lengkap: [docs/id/reproducibility.md](docs/id/reproducibility.md).

---

## 10. Dokumentasi Tambahan & Referensi

* **Indeks Dokumentasi:** [docs/README.md](docs/README.md)
* **Bahasa Indonesia:** [Dataset Provenance](docs/id/dataset_provenance.md) · [Methodology](docs/id/methodology.md) · [Experiments](docs/id/experiments.md) · [Model Card](docs/id/model_card.md) · [Evaluation](docs/id/evaluation.md) · [Architecture](docs/id/architecture.md) · [Reproducibility](docs/id/reproducibility.md) · [Deployment](docs/id/deployment.md) · [Limitations](docs/id/limitations.md) · [Troubleshooting](docs/id/troubleshooting.md)
* **English:** [Full English Documentation](docs/en/README.md)
* **Komponen:** [backend/README.md](backend/README.md) · [frontend/README.md](frontend/README.md) · [models/README.md](models/README.md) · [reports/README.md](reports/README.md) · [assets/README.md](assets/README.md) · [notebooks/README.md](notebooks/README.md) · [scripts/README.md](scripts/README.md)
* **Lisensi:** Kode proyek ini berlisensi [MIT License](LICENSE).
