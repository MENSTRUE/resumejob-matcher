# Evaluation & Error Analysis

## Final Held-Out Test Evaluation (`n = 3,583` pairs, `1,218` candidates)
Champion `gbr_regressor` was evaluated once on the held-out test split:
* **RMSE:** `0.0203` (95% Bootstrap CI, 500 resamples: `0.0194 – 0.0211`)
* **MAE:** `0.0147`
* **R²:** `0.6924`
* **Spearman Rank Correlation:** `0.8106`
* **Pearson Correlation:** `0.8344`

## Interpretation & Error Analysis
1. **Unseen Candidate Generalization:** Test performance (`RMSE 0.0203`, `R² 0.6924`) tracks closely and slightly improves over validation (`RMSE 0.0216`, `R² 0.6635`), confirming zero candidate leakage and strong generalization.
2. **Residual Distribution:** Prediction errors are symmetrically centered near `0.0` (see `assets/plots/03_test_evaluation.png`).
3. **Top Errors:** The 25 largest absolute errors are archived in `reports/test_errors_top.csv` for edge-case inspection.
