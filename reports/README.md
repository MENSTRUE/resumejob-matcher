# Reports — Experiment Evidence & Audits

Seluruh laporan di folder ini diekspor otomatis dari `notebooks/day68_resumejob_matcher.ipynb` tanpa suntingan manual.

## Daftar File Laporan
* `experiment_config.json`: Seed (`42`), hyperparameter, model embedding (`all-MiniLM-L6-v2`), dan URL dataset hulu.
* `auxiliary_sources_audit.json`: Audit ukuran dan skema seluruh 4 file input (`cv.csv`, `job.csv`, `matches.csv`, `resume_score_details.jsonl`).
* `dataset_audit.json` & `split_summary.csv`: Statistik 24.000 pasangan (`train=16.682`, `val=3.735`, `test=3.583`).
* `leakage_audit.json`: Bukti `GroupShuffleSplit` pada `candidate_id` (`0` overlap lintas split).
* `validation_comparison.csv` & `validation_selection.json`: Perbandingan 4 model pada `val` dan penguncian champion `gbr_regressor` (`RMSE=0.021625`, `R²=0.6635`).
* `history_pytorch_mlp.csv`: Riwayat training MSE & validation RMSE per epoch untuk `pytorch_mlp`.
* `test_metrics.json`: Evaluasi satu kali pada held-out test (`RMSE=0.0203`, 95% CI `0.0194–0.0211`, `MAE=0.0147`, `R²=0.6924`, `Spearman=0.8106`, `Pearson=0.8344`).
* `test_errors_top.csv`: 25 pasangan dengan *absolute error* terbesar untuk analisis kesalahan.
* `onnx_validation.json`: Validasi paritas numerik ONNX CPU (`passed: true`, `max_abs_diff=5.96e-8`, `median_ms_cpu=0.0129`).
* `artifact_manifest.json`: Checksum SHA-256 seluruh artefak eksperimen.
