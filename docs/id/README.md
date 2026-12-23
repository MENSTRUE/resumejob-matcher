# Dokumentasi Teknis — Bahasa Indonesia (`docs/id/`)

Dokumentasi teknis lengkap untuk **Day 68: ResumeJob Matcher Studio v2**. Seluruh metrik dan status implementasi mengacu langsung pada artefak aktual di `reports/` dan `models/`.

* [dataset_provenance.md](dataset_provenance.md) — Dataset Card: sumber hulu Hugging Face, lisensi, cara memperoleh ulang, dan audit *Group Split*.
* [methodology.md](methodology.md) — `all-MiniLM-L6-v2`, TF-IDF/SVD, rekayasa 14 fitur *pairwise*, dan pelatihan model.
* [experiments.md](experiments.md) — Desain eksperimen, perbandingan 4 model pada validasi, dan logika seleksi champion.
* [model_card.md](model_card.md) — Model Card lengkap untuk `gbr_regressor` (`models/resume_job_matcher.onnx`).
* [evaluation.md](evaluation.md) — Evaluasi held-out test, korelasi Spearman/Pearson, interval kepercayaan, dan analisis error.
* [architecture.md](architecture.md) — Arsitektur FastAPI, React/TS, CLI, dependensi, dan kontrak API.
* [reproducibility.md](reproducibility.md) — Seed, environment, SHA-256 manifest, backup, dan panduan *disaster recovery*.
* [deployment.md](deployment.md) — Konfigurasi lokal, variabel lingkungan, keamanan, dan kesiapan produksi.
* [limitations.md](limitations.md) — Keterbatasan teknis, domain shift, etika, dan batas klaim ilmiah.
* [troubleshooting.md](troubleshooting.md) — Daftar masalah umum di Windows PowerShell, cache Hugging Face, sklearn, dan Vite.
