# ResumeJob Matcher Studio v2 — Day 68/100

[![Day](https://img.shields.io/badge/100%20Days%20of%20Projects-Day%2068-38bdf8?style=flat-square)](#)
[![Champion](https://img.shields.io/badge/Champion-GBR%20ONNX%20CPU-10b981?style=flat-square)](models/README.md)
[![Held-Out R2](https://img.shields.io/badge/Held--Out%20R2-0.6924-38bdf8?style=flat-square)](reports/README.md)
[![Spearman](https://img.shields.io/badge/Held--Out%20Spearman-0.8106-10b981?style=flat-square)](reports/README.md)
[![ONNX Latency](https://img.shields.io/badge/ONNX%20CPU%20Median-0.0129%20ms-f59e0b?style=flat-square)](reports/README.md)
[![Tests](https://img.shields.io/badge/Backend%20Pytest-3%2F3%20Passed-10b981?style=flat-square)](backend/README.md)
[![Frontend Build](https://img.shields.io/badge/Vite%20Build-Passed-38bdf8?style=flat-square)](frontend/README.md)
[![License](https://img.shields.io/badge/License-MIT-slate?style=flat-square)](LICENSE)

> **Navigasi Dokumentasi Bilingual:** [🇮🇩 Dokumentasi Lengkap (ID)](docs/id/README.md) · [🇬🇧 Full Documentation (EN)](docs/en/README.md) · [📚 Indeks Docs](docs/README.md) · [🤖 Aturan Agent (`AGENTS.md`)](AGENTS.md)

---

## 1. Gambaran Umum & Ringkasan Eksekutif

**ResumeJob Matcher Studio v2** adalah proyek ke-68 dalam seri **100 Days of Projects** yang membangun sistem analisis kecocokan CV terhadap deskripsi pekerjaan (*job description*) secara transparan, dapat diaudit, dan berjalan penuh pada CPU lokal.

Sistem ini menggabungkan **Dense Sentence Embeddings (`sentence-transformers/all-MiniLM-L6-v2`)**, **representasi leksikal-laten (`TF-IDF 15k + TruncatedSVD 128`)**, **ekstraksi *skill overlap* & *missing keywords***, serta **fitur profil terstruktur** (gap pengalaman, kesesuaian kategori, dan *education overlap*) ke dalam **14 fitur *pairwise*** yang diprediksi oleh **Gradient Boosting Regressor (`gbr_regressor`)** hasil ekspor **ONNX CPU (`ir_version=10`, `opset=17`, median `0.0129 ms`)**.

Pada evaluasi satu kali terhadap **held-out test set (`n = 3.583` pasangan, `1.218` kandidat unik yang 100% terpisah dari training)**, model mencapai **RMSE `0.0203` (95% CI `0.0194–0.0211`)**, **MAE `0.0147`**, **R² `0.6924`**, **Spearman `0.8106`**, dan **Pearson `0.8344`**. Seluruh pipeline sudah terhubung ke **Backend FastAPI modular**, **Frontend React + TypeScript + Tailwind CSS**, dan **CLI checker**.

---

## 2. Masalah Nyata, Target Pengguna & Use Cases

### Pernyataan Masalah Nyata
Pelamar kerja sering mengirimkan CV yang sama ke berbagai lowongan tanpa mengetahui secara objektif seberapa selaras pengalaman mereka dengan deskripsi pekerjaan atau kata kunci teknis (*keywords*) apa saja yang terlewat. Di sisi lain, pencocokan kata kunci mentah (*exact string matching*) sering gagal menangkap kemiripan semantik (misalnya *"ML deployment API"* vs *"production model serving"*).

### Target Pengguna & Skenario Penggunaan
* **Pelamar Kerja & Fresh Graduate:** Melakukan *self-check* CV terhadap lowongan target sebelum melamar, melihat *missing keywords*, dan memprioritaskan penyesuaian CV.
* **Career Coach / Mentor Karier:** Mengaudit kecocokan profil kandidat berdasarkan bukti terukur (semantik, *skill coverage*, dan gap pengalaman).
* **AI/ML Engineer & Peneliti:** Menggunakan proyek ini sebagai referensi end-to-end *pairwise regression* bebas kebocoran data (*zero-leakage group split*) dengan ekspor ONNX CPU.

---

## 3. Tujuan, Pertanyaan Riset, Scope & Non-Goals

### Tujuan & Pertanyaan Riset
1. **RQ1:** Apakah penggabungan *dense sentence embeddings* (`all-MiniLM-L6-v2`) + TF-IDF/SVD + fitur profil terstruktur mampu memprediksi skor kecocokan CV–Job secara konsisten pada kandidat yang belum pernah dilihat (*unseen candidates*)?
2. **RQ2:** Model regresi mana (`Ridge`, `GradientBoostingRegressor`, `PyTorch Pairwise MLP`) yang menghasilkan *generalization* terbaik pada validation set dengan *zero candidate leakage*?
3. **RQ3:** Apakah champion model dapat diekspor ke ONNX CPU dengan paritas numerik `< 1e-4` dan diintegrasikan ke aplikasi *full-stack* interaktif?

### Scope & Non-Goals
* **In-Scope:** Skor regresi kecocokan (`0.0–1.0` / `0–100%`), *skill overlap*, *missing keywords*, rekomendasi penyesuaian CV, REST API, antarmuka web interaktif, dan CLI.
* **Non-Goals (Batas Tegas):** **BUKAN sistem keputusan *hiring* otomatis (ATS auto-rejector)**. Sistem ini tidak menilai kepribadian, tidak menggantikan wawancara manusia, dan belum mendukung parsing otomatis file PDF/DOCX mentah (input saat ini berupa teks).

---

## 4. Before — Now — Next

| Fase | Kondisi & Progres Aktual |
| :--- | :--- |
| **Before** | Evaluasi kecocokan CV–Job masih dilakukan manual atau hanya mengandalkan *overlap* kata mentah tanpa *dense embeddings*, tanpa pemisahan grup kandidat, tanpa model ONNX terverifikasi, dan tanpa aplikasi interaktif. |
| **Now (Verified)** | Dataset 24.000 pasangan diaudit dengan `GroupShuffleSplit` (`candidate_id`, `0` overlap lintas split); champion `gbr_regressor` diekspor ke `models/resume_job_matcher.onnx` (`max_abs_diff=5.96e-8`, `0.0129 ms`); Held-Out Test R² `0.6924`, Spearman `0.8106`; Backend FastAPI lulus `pytest` (`3/3 PASSED`), Frontend React/TS/Tailwind lulus `npm run build` (`2.03s`) dan berjalan lokal; CLI `scripts/match_cli.py` dan screenshot aplikasi nyata sudah terarsip. |
| **Next (Planned)** | Penambahan parser unggah PDF/DOCX CV, perluasan leksikon *skill* lintas industri non-IT, kuantisasi ONNX untuk encoder `all-MiniLM-L6-v2` agar latensi end-to-end turun di bawah `50 ms`, pengujian UI otomatis (Vitest/Playwright), dan kontainerisasi Docker. |

---

## 5. Status Implementasi & Kematangan Fitur

| Komponen / Fitur | Status | Bukti Verifikasi |
| :--- | :---: | :--- |
| Notebook Eksperimen Kaggle (`notebooks/day68_resumejob_matcher.ipynb`) | ✅ Implemented & Verified | Dieksekusi penuh (GPU CUDA), menghasilkan 22 artefak teraudit |
| Zero-Leakage Group Split (`candidate_id`) | ✅ Implemented & Verified | `reports/leakage_audit.json` (`cross_split_candidate_overlap: 0`) |
| Ekspor ONNX CPU (`models/resume_job_matcher.onnx`) | ✅ Implemented & Verified | `reports/onnx_validation.json` (`passed: true`, `0.0129 ms`) |
| Backend FastAPI (`/health`, `/api/v1/metrics`, `/api/v1/match`) | ✅ Implemented & Verified | `python -m pytest -v` -> `3 passed` (`scikit-learn==1.6.1`) |
| Frontend Studio (Form CV/Job, 2 Presets, Skill Gap, Export JSON) | ✅ Implemented & Verified | `npm run build` (`tsc && vite build`) + screenshot aplikasi berjalan |
| CLI Matcher (`scripts/match_cli.py`) | ✅ Implemented | Siap dipakai lokal; belum diuji dalam CI pipeline |
| Parser Upload PDF/DOCX & Uji UI Otomatis (Vitest/Playwright) | ⏳ Planned | Belum diimplementasikan |
| Cloud Deployment & Docker | ⏳ Planned | Panduan kesiapan tersedia di [docs/id/deployment.md](docs/id/deployment.md) |

---

## 6. Arsitektur Sistem & Alur End-to-End

```mermaid
flowchart LR
  U[Pelamar / Browser UI :5173 / CLI] -->|HTTP JSON| API[FastAPI Backend :8000]
  API --> EMB[all-MiniLM-L6-v2 CPU: CV, Job, Position & Title]
  API --> LEX[TF-IDF 15k + SVD 128 + Skill Lexicon Extractor]
  API --> PROF[Profile Features: Exp Gap/Ratio, Edu Overlap, Category]
  EMB --> FEAT[14 Pairwise Features + StandardScaler]
  LEX --> FEAT
  PROF --> FEAT
  FEAT --> ONNX[ONNX Runtime CPU: resume_job_matcher.onnx]
  ONNX -->|Score + Matched/Missing Skills + Recommendations| U
```

* **Pemisahan Latensi (Transparan):** Inferensi regressor ONNX CPU saja membutuhkan median **`0.0129 ms`**. Inferensi *end-to-end* pada API (termasuk encoding `all-MiniLM-L6-v2` pada CPU untuk 4 segmen teks) terukur sekitar **`~204 ms`** pada pengujian lokal.

### Tangkapan Layar Aplikasi Nyata

![ResumeJob Matcher Studio v2 — Live Application](assets/screenshots/Screenshot%202026-12-22%20194837.png)
*Gambar 1: Tangkapan layar nyata `ResumeJob Matcher Studio v2` berjalan lokal (`http://localhost:5173`) terhubung langsung ke Backend FastAPI (`ONNX Ready · gbr_regressor`), menampilkan metrik Held-Out Test (`R² 0.6924 / Spearman 0.8106`), Zero-Leakage (`0 Overlap`), paritas ONNX (`0.0129 ms`), serta hasil analisis interaktif (`75.4% STRONG MATCH`, `7` matched skills, `2` missing keywords, dan breakdown fitur).*

---

## 7. Sumber Dataset, Provenance, Lisensi & Audit

Folder `datasets/` **sengaja tidak disimpan di Git** sesuai *Fixed Standard*. Data berasal dari 2 sumber publik Hugging Face yang dikemas di Kaggle (`/kaggle/input/datasets/loliwibu/day-68-dataset/day68_resumejob_matcher`):

| File di Kaggle | Sumber Hulu Asli (URL) | Peran dalam Eksperimen | Lisensi Hulu |
| :--- | :--- | :--- | :--- |
| `cv.csv`, `job.csv`, `matches.csv` | [nonameee12233/job-resume-matching](https://huggingface.co/datasets/nonameee12233/job-resume-matching) | **Korpus Utama:** profil kandidat, lowongan pekerjaan, dan skor kecocokan (`final_score`, `label_strength`) | Periksa kartu dataset HF *(belum diverifikasi untuk komersial)* |
| `resume_score_details.jsonl` | [ThanuraRukshan/resume-score-details](https://huggingface.co/datasets/ThanuraRukshan/resume-score-details) | **Sumber Sekunder Teraudit:** tercatat di `reports/auxiliary_sources_audit.json`, tidak digabung ke split regresi utama | Periksa kartu dataset HF *(belum diverifikasi untuk komersial)* |

### Definisi Target, Pembersihan & Split Data
* **Target Regresi:** `final_score` (kontinu pada rentang `[0.0, 1.0]`, rata-rata `0.5856`).
* **Pembersihan Teks & Profil:** Penghapusan URL, normalisasi spasi, parsing daftar skill JSON/delimiter menjadi *lowercase set*, *clipping* pengalaman `0–40` tahun, dan penyeragaman kategori (*uppercase*).
* **Zero-Leakage Group Split:** `GroupShuffleSplit` berbasis `candidate_id` (70% train / 15% val / 15% test) memastikan **`cross_split_candidate_overlap = 0` (`verified_disjoint: true`)**. Seluruh `TfidfVectorizer`, `TruncatedSVD`, dan `StandardScaler` di-`fit` **hanya pada split `train`**.

| Split | Jumlah Pasangan | Kandidat Unik | Mean `final_score` | Std `final_score` |
| :--- | ---: | ---: | ---: | ---: |
| `train` | 16.682 | 5.683 | 0.5858 | 0.0355 |
| `val` | 3.735 | 1.218 | 0.5849 | 0.0373 |
| `test` (Held-Out) | 3.583 | 1.218 | 0.5854 | 0.0366 |
| **Total Digunakan** | **24.000** | **8.119** | **0.5856** | — |

![Dataset Overview](assets/plots/01_dataset_overview.png)
*Gambar 2: Distribusi target `final_score` per split (kiri) dan distribusi `label_strength` (kanan) dari `assets/plots/01_dataset_overview.png`.*

---

## 8. Metodologi, Desain Eksperimen & Seleksi Champion

### 14 Fitur Pairwise Input Model
1. **Dense Semantic (all-MiniLM-L6-v2):** `sbert_cosine`, `title_sbert_cosine`
2. **Lexical & Latent (Train-only TF-IDF 15k + SVD 128):** `tfidf_cosine`, `svd_cosine`, `word_jaccard`, `length_ratio`
3. **Skill Gap:** `skill_coverage`, `skill_jaccard`, `matched_skills_log`, `missing_skills_log`
4. **Structured Profile:** `category_match`, `exp_gap`, `exp_ratio`, `edu_overlap`

### Perbandingan Validasi (`n = 3.735` pasangan, `1.218` kandidat)
Seleksi champion dilakukan **murni pada validation set** berdasarkan **RMSE terendah** (*tie-breaker*: R² tertinggi), khusus dari model *trainable* (`SEED = 42`):

| Model | Trainable | Val RMSE ↓ | Val MAE ↓ | Val R² ↑ | Val Spearman ↑ | Val Pearson ↑ | Status |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | :---: |
| **`gbr_regressor`** | Ya | **0.021625** | **0.015442** | **0.663455** | **0.805160** | **0.817366** | 🏆 **Champion** |
| `pytorch_mlp` | Ya | 0.025000 | 0.018775 | 0.550227 | 0.715579 | 0.742401 | Pembanding |
| `ridge_regressor` | Ya | 0.027959 | 0.021564 | 0.437442 | 0.626232 | 0.661920 | Pembanding |
| `baseline_mean` | Tidak | 0.037287 | 0.028371 | -0.000549 | 0.000000 | 0.000000 | Baseline |

![Learning Curves & Validation Comparison](assets/plots/02_learning_curves.png)
*Gambar 3: Kurva Validation RMSE `pytorch_mlp` per epoch dan perbandingan Validation RMSE seluruh model (`assets/plots/02_learning_curves.png`).*

---

## 9. Evaluasi Final Held-Out Test & Interpretasi Hasil

Champion `gbr_regressor` dievaluasi **satu kali** pada held-out test set (`n = 3.583` pasangan, `1.218` kandidat unik yang belum pernah dilihat saat training maupun tuning):

| Metrik Held-Out Test | Nilai | Keterangan |
| :--- | ---: | :--- |
| **RMSE** | **0.0203** | 95% Bootstrap CI (500 resample): `0.0194 – 0.0211` |
| **MAE** | **0.0147** | Rata-rata selisih absolut ~1.47 poin persentase |
| **R²** | **0.6924** | Menjelaskan ~69.2% varians `final_score` pada kandidat baru |
| **Spearman Correlation** | **0.8106** | Konsistensi peringkat kecocokan antar-pasangan sangat kuat |
| **Pearson Correlation** | **0.8344** | Korelasi linear tinggi antara prediksi dan skor aktual |

*(Catatan tugas regresi: Karena proyek ini merupakan tugas regresi kontinu dan bukan klasifikasi diskrit, metrik per-kelas dan confusion matrix tidak berlaku; sebagai gantinya analisis kesalahan menggunakan residual distribution dan 25 error absolut terbesar pada `reports/test_errors_top.csv`.)*

![Test Evaluation](assets/plots/03_test_evaluation.png)
*Gambar 4: Scatter Actual vs Predicted (kiri) dan distribusi residual pada held-out test set (kanan) dari `assets/plots/03_test_evaluation.png`.*

> **Interpretasi Jujur:** Performa held-out test (`RMSE 0.0203`, `R² 0.6924`) sedikit lebih baik dari validasi (`RMSE 0.0216`, `R² 0.6635`), membuktikan tidak terjadi *overfitting* terhadap kandidat training. Namun, karena rentang `final_score` di dataset asal sempit (`0.585 ± 0.036`), pengguna disarankan selalu membaca skor bersama **daftar *Matched Skills*, *Missing Keywords*, dan *Recommendations***.

---

## 10. Artefak Model, Kontrak Inferensi, Backend & Frontend

* **Artefak Utama (`models/`):** `resume_job_matcher.onnx` (IR=10, Opset=17, input `pair_features` `[batch, 14]`, `max_abs_diff=5.96e-8`), `text_featurizer.joblib` (`scikit-learn==1.6.1`), `gbr_regressor.joblib`, `ridge_regressor.joblib`, `pytorch_mlp.pt`, dan `model_metadata.json`.
* **Backend API (`backend/`):** FastAPI modular dengan endpoint `GET /health`, `GET /api/v1/metrics`, dan `POST /api/v1/match`. Validasi input melalui Pydantic v2 (`min_length=10`, HTTP 422 untuk input kosong). Detail lengkap: [backend/README.md](backend/README.md).
* **Frontend Studio (`frontend/`):** React 18 + TypeScript + Tailwind CSS dengan 2 preset skenario (*Strong Match* & *Career Switch*), panel metrik live, visualisasi *Matched/Missing Skills*, breakdown fitur, rekomendasi penyesuaian CV, dan **Export JSON Report**. Detail lengkap: [frontend/README.md](frontend/README.md).

---

## 11. Struktur Repository Aktual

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
├── models/
│   ├── README.md
│   ├── resume_job_matcher.onnx                # Champion GBR ONNX CPU
│   ├── text_featurizer.joblib                 # TF-IDF + SVD + StandardScaler
│   ├── gbr_regressor.joblib
│   ├── ridge_regressor.joblib
│   ├── pytorch_mlp.pt
│   └── model_metadata.json
├── reports/                                   # 12 file JSON/CSV audit, metrik & SHA-256 manifest
├── assets/
│   ├── README.md
│   ├── plots/                                 # 01_dataset_overview.png, 02_learning_curves.png, 03_test_evaluation.png
│   ├── diagrams/                              # inference_pipeline.mmd
│   ├── screenshots/                           # Screenshot 2026-12-22 194837.png
│   └── examples/
├── backend/                                   # FastAPI modular + SBERT + ONNX CPU + pytest
├── frontend/                                  # React 18 + TS + Vite + Tailwind CSS
├── docs/
│   ├── README.md                              # Indeks navigasi bilingual
│   ├── id/                                    # 11 dokumen teknis Bahasa Indonesia
│   └── en/                                    # 11 dokumen teknis Bahasa Inggris
└── scripts/
    ├── README.md
    └── match_cli.py                           # CLI matcher lokal
```

---

## 12. Persyaratan, Instalasi, Menjalankan & Pengujian (Windows PowerShell)

### Persyaratan Hardware & Software
* **OS:** Windows 10/11 (PowerShell), Linux, atau macOS.
* **RAM:** Minimal 4 GB (disarankan 8 GB untuk menjalankan `all-MiniLM-L6-v2` + Node dev server).
* **Software:** Python `3.11+` (wajib `scikit-learn==1.6.1`), Node.js `18+` & `npm`.
* **Jaringan:** Diperlukan sekali saat *first run* untuk mengunduh bobot `sentence-transformers/all-MiniLM-L6-v2` (~90 MB) ke cache Hugging Face lokal.

### 1. Setup & Pengujian Backend (`pytest`)
```powershell
Set-Location "D:\porto\100 day\day 68\backend"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -v
```

### 2. Menjalankan Backend API (`http://127.0.0.1:8000`)
```powershell
Set-Location "D:\porto\100 day\day 68\backend"
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000
```

### 3. Setup, Build & Menjalankan Frontend (`http://localhost:5173`)
```powershell
Set-Location "D:\porto\100 day\day 68\frontend"
npm install
npm run build
npm run dev
```

### 4. Inferensi Tanpa Menjalankan Server (CLI)
```powershell
Set-Location "D:\porto\100 day\day 68"
.\backend\.venv\Scripts\python.exe scripts\match_cli.py --cv "ML Engineer with Python, PyTorch, ONNX, FastAPI, Docker, SQL" --job "Hiring ML Engineer with Python, PyTorch, ONNX, Kubernetes, CI/CD"
```

---

## 13. Reproducibility, Backup, Disaster Recovery & Deployment

* **Reproducibility:** Global `SEED = 42`, seluruh 21 artefak diverifikasi dengan SHA-256 pada `reports/artifact_manifest.json`.
* **Backup & Disaster Recovery:** Jika file model/laporan lokal rusak atau hilang, jalankan ulang `notebooks/day68_resumejob_matcher.ipynb` menggunakan 2 dataset publik Hugging Face pada Bagian 7, cocokkan SHA-256 manifest, lalu jalankan `python -m pytest -v` dan `npm run build`. Panduan lengkap: [docs/id/reproducibility.md](docs/id/reproducibility.md).
* **Kesiapan Deployment:** Terverifikasi untuk **pengembangan dan pemakaian lokal**. Panduan variabel lingkungan, keamanan CORS, dan kesiapan kontainer tersedia di [docs/id/deployment.md](docs/id/deployment.md).

---

## 14. Keamanan, Privasi, Keterbatasan & Batas Klaim

* **Keamanan & Privasi:** Teks CV dan deskripsi pekerjaan diproses seluruhnya di memori lokal dan tidak disimpan ke database maupun dikirim ke pihak ketiga.
* **Keterbatasan Utama:**
  1. Ekstraktor skill otomatis (`backend/app/inference/skills.py`) saat ini berfokus pada domain teknologi, data, dan produk.
  2. Teks input *dense embedding* dipotong pada 1.200 karakter pertama dan korpus training dominan berbahasa Inggris.
  3. Rentang target `final_score` relatif sempit (`0.585 ± 0.036`).
* **Batas Klaim Ilmiah:** Keberhasilan inferensi API (`HTTP 200`) tidak berarti skor adalah ukuran kelayakan kerja absolut. Proyek ini berstatus **prototipe riset fungsional**, bukan sistem *production* multi-tenant.

---

## 15. Roadmap, Troubleshooting & FAQ

### Roadmap Prioritas
* **P1 (High):** Dukungan unggah file CV PDF/DOCX + ekstraksi teks lokal (*acceptance*: unit test parsing PDF/DOCX lulus).
* **P2 (Medium):** Kuantisasi INT8 ONNX untuk encoder `all-MiniLM-L6-v2` (*acceptance*: latensi end-to-end `< 60 ms` di CPU).
* **P3 (Low):** Pengujian E2E Playwright + Dockerfile multi-stage (*acceptance*: CI GitHub Actions hijau).

### Troubleshooting Singkat
* **Badge `API Offline` padahal tombol Analyze berjalan:** Refresh browser (`F5`) setelah log Uvicorn menampilkan `Application startup complete`.
* **Warning symlink Hugging Face di Windows:** Aman diabaikan, atau jalankan `$env:HF_HUB_DISABLE_SYMLINKS_WARNING="1"`.
* Detail lengkap: [docs/id/troubleshooting.md](docs/id/troubleshooting.md).

### FAQ
* **Apakah harus training ulang untuk menjalankan aplikasi?** Tidak. Model ONNX (`models/resume_job_matcher.onnx`) dan featurizer (`models/text_featurizer.joblib`) sudah tersedia langsung di repository.
* **Apakah bisa dipakai untuk CV berbahasa Indonesia?** Bisa dijalankan, namun akurasi semantik pada Bahasa Indonesia penuh belum dievaluasi secara kuantitatif karena korpus training berbahasa Inggris.

---

## 16. Lisensi, Atribusi & Referensi

* **Lisensi Kode:** [MIT License](LICENSE) — © 2026 Wafa Bila Syaefurokhman.
* **Atribusi Model & Dataset Pihak Ketiga:**
  * `sentence-transformers/all-MiniLM-L6-v2` (Apache-2.0, Hugging Face / SBERT).
  * `nonameee12233/job-resume-matching` & `ThanuraRukshan/resume-score-details` (Hugging Face).
* **Dokumentasi Tambahan:**
  * [docs/README.md](docs/README.md) · [docs/id/README.md](docs/id/README.md) · [docs/en/README.md](docs/en/README.md)
  * [backend/README.md](backend/README.md) · [frontend/README.md](frontend/README.md) · [models/README.md](models/README.md) · [reports/README.md](reports/README.md) · [assets/README.md](assets/README.md) · [notebooks/README.md](notebooks/README.md) · [scripts/README.md](scripts/README.md)
