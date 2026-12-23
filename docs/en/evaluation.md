# Evaluation & Error Analysis

## Held-Out Test Evaluation (`n = 3,583` pairs, `1,218` candidates)
* **RMSE:** `0.0203` (95% Bootstrap CI, 500 resamples: `0.0194 – 0.0211`)
* **MAE:** `0.0147`
* **R²:** `0.6924`
* **Spearman Rank Correlation:** `0.8106`
* **Pearson Correlation:** `0.8344`

## Interpretation & Error Analysis
Held-out test performance (`RMSE 0.0203`, `R² 0.6924`) tracks closely with validation (`RMSE 0.0216`, `R² 0.6635`), confirming generalization to unseen candidates. The top 25 highest absolute error pairs are saved in `reports/test_errors_top.csv` for error inspection.
