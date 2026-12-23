# Technical Documentation — English (`docs/en/`)

Complete technical documentation for **Day 68: ResumeJob Matcher Studio v2**. All metrics and implementation statuses strictly reflect verified artifacts in `reports/` and `models/`.

* [dataset_provenance.md](dataset_provenance.md) — Upstream Hugging Face sources, licensing, and Group Split audit.
* [methodology.md](methodology.md) — `all-MiniLM-L6-v2`, TF-IDF/SVD, 14 pairwise features, and model training.
* [experiments.md](experiments.md) — Experiment design, 4-model comparison, and champion selection logic.
* [model_card.md](model_card.md) — Model card for `gbr_regressor` (`resume_job_matcher.onnx`).
* [evaluation.md](evaluation.md) — Validation, held-out test metrics, Spearman/Pearson correlation, and error analysis.
* [architecture.md](architecture.md) — FastAPI, React/TS, CLI architecture, and API contracts.
* [reproducibility.md](reproducibility.md) — Seed, environment, SHA-256 manifest, backup & disaster recovery.
* [deployment.md](deployment.md) — Local execution, environment variables, security, and production readiness.
* [limitations.md](limitations.md) — Model limitations, skill lexicon scope, ethics, and scientific claim boundaries.
* [troubleshooting.md](troubleshooting.md) — Common fixes for Windows PowerShell, Hugging Face cache, and Vite.
