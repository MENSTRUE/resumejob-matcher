# Assets — Visual Evidence, Screenshots & Diagrams

Seluruh aset visual di folder ini berasal dari eksekusi nyata notebook eksperimen dan aplikasi lokal.

## Inventaris Aset Aktual
* `plots/01_dataset_overview.png`: Histogram target `final_score` per split (`train`, `val`, `test`) dan distribusi `label_strength`.
* `plots/02_learning_curves.png`: Kurva Validation RMSE `pytorch_mlp` (30 epoch) dan perbandingan Validation RMSE seluruh model.
* `plots/03_test_evaluation.png`: Scatter plot Actual vs Predicted dan histogram residual pada held-out test set (`n=3.583`).
* `diagrams/inference_pipeline.mmd`: Diagram Mermaid alur ekstraksi 14 fitur dan inferensi `resume_job_matcher.onnx`.
* `screenshots/Screenshot 2026-12-22 194837.png`: Tangkapan layar nyata `ResumeJob Matcher Studio v2` berjalan lokal (`ONNX Ready · gbr_regressor`, menampilkan kartu metrik live dan hasil analisis `75.4% STRONG MATCH`).
* `examples/`: Saat ini kosong (`.gitkeep`); contoh output JSON dapat diekspor langsung dari UI atau `scripts/match_cli.py --json`.
