# Reports — Experiment Evidence & Audits

Seluruh file di folder ini diekspor otomatis dari `notebooks/day68_resumejob_matcher.ipynb` tanpa suntingan manual dan menjadi *source of truth* metrik proyek.

## Inventaris Laporan
* `experiment_config.json`: Seed (`42`), hyperparameter, model embedding (`sentence-transformers/all-MiniLM-L6-v2`), versi Python/PyTorch, dan URL hulu dataset.
* `auxiliary_sources_audit.json`: Audit ukuran dan skema seluruh 4 file input (`cv.csv`, `job.csv`, `matches.csv`, `resume_score_details.jsonl`).
* `dataset_audit.json` & `split_summary.csv`: Statistik 24.000 pasangan (`train=16.682`, `val=3.735`, `test=3.583`, total `8.119` kandidat unik, `1.078` lowongan unik).
* `leakage_audit.json`: Bukti `GroupShuffleSplit` berbasis `candidate_id` dengan `cross_split_candidate_overlap: 0` (`verified_disjoint: true`).
* `validation_comparison.csv` & `validation_selection.json`: Perbandingan 4 model pada `val` (`n=3.735`) dan penguncian champion `gbr_regressor` (`RMSE=0.021625`, `R²=0.663455`, `Spearman=0.805160`).
* `history_pytorch_mlp.csv`: Riwayat training MSE dan validation RMSE/MAE/R² per epoch (`1–30`) untuk `pytorch_mlp`.
* `test_metrics.json`: Evaluasi satu kali pada held-out test (`n=3.583` pasangan, `1.218` kandidat): `RMSE=0.0203` (95% CI `0.0194–0.0211`), `MAE=0.0147`, `R²=0.6924`, `Spearman=0.8106`, `Pearson=0.8344`.
* `test_errors_top.csv`: 25 pasangan dengan *absolute error* terbesar untuk analisis kesalahan.
* `onnx_validation.json`: Verifikasi paritas numerik ONNX CPU (`passed: true`, `max_abs_diff=5.96e-8`, `median_ms_cpu=0.0129`).
* `artifact_manifest.json`: Checksum SHA-256 seluruh artefak penelitian untuk verifikasi integritas dan pemulihan.
