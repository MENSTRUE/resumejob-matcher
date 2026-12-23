# Technical Documentation — English (`docs/en/`)

Complete technical documentation for **Day 68: ResumeJob Matcher Studio v2**. All metrics and implementation statuses strictly reflect verified artifacts in `reports/` and `models/`.

* [dataset_provenance.md](dataset_provenance.md) — Dataset Card: upstream Hugging Face sources, licensing, re-acquisition, and Group Split audit.
* [methodology.md](methodology.md) — `all-MiniLM-L6-v2`, TF-IDF/SVD, 14 pairwise features, and model training.
* [experiments.md](experiments.md) — Experiment design, 4-model validation comparison, and champion selection logic.
* [model_card.md](model_card.md) — Complete Model Card for `gbr_regressor` (`models/resume_job_matcher.onnx`).
* [evaluation.md](evaluation.md) — Held-out test evaluation, Spearman/Pearson correlation, confidence intervals, and error analysis.
* [architecture.md](architecture.md) — FastAPI, React/TS, CLI architecture, dependencies, and API contracts.
* [reproducibility.md](reproducibility.md) — Seed, environment, SHA-256 manifest, backup, and disaster recovery guide.
* [deployment.md](deployment.md) — Local configuration, environment variables, security, and production readiness.
* [limitations.md](limitations.md) — Technical limitations, domain shift, ethics, and scientific claim boundaries.
* [troubleshooting.md](troubleshooting.md) — Common fixes for Windows PowerShell, Hugging Face cache, sklearn, and Vite.
