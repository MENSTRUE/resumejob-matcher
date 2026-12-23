# Dokumentasi Teknis — Bahasa Indonesia (`docs/id/`)

Dokumentasi lengkap untuk **Day 68: ResumeJob Matcher Studio v2**. Seluruh angka dan status disinkronkan dengan artefak aktual di `reports/` dan `models/`.

* [dataset_provenance.md](dataset_provenance.md) — Sumber hulu Hugging Face, lisensi, dan audit *Group Split*.
* [methodology.md](methodology.md) — `all-MiniLM-L6-v2`, TF-IDF/SVD, ekstraksi 14 fitur, dan pelatihan model.
* [experiments.md](experiments.md) — Desain eksperimen, perbandingan 4 model, dan seleksi champion.
* [model_card.md](model_card.md) — Kartu model `gbr_regressor` (`resume_job_matcher.onnx`).
* [evaluation.md](evaluation.md) — Hasil validasi, held-out test, korelasi Spearman/Pearson, dan error analysis.
* [architecture.md](architecture.md) — Arsitektur FastAPI, React/TS, CLI, dan kontrak API.
* [reproducibility.md](reproducibility.md) — Seed, environment, SHA-256 manifest, backup & disaster recovery.
* [deployment.md](deployment.md) — Panduan menjalankan lokal, variabel lingkungan, keamanan, dan kesiapan produksi.
* [limitations.md](limitations.md) — Keterbatasan model, kamus skill, etika, dan batas klaim ilmiah.
* [troubleshooting.md](troubleshooting.md) — Solusi error umum di Windows PowerShell, Hugging Face cache, dan Vite.
