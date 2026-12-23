# Model Card — ResumeJob Matcher v2 (`gbr_regressor` ONNX)

## Model Summary
* **Artifact:** `models/resume_job_matcher.onnx` (exported from `GradientBoostingRegressor`).
* **Supporting Encoder:** `sentence-transformers/all-MiniLM-L6-v2` + `models/text_featurizer.joblib` (`scikit-learn==1.6.1`).
* **Task:** Continuous CV-to-Job similarity score regression on `[0.0, 1.0]`.
* **I/O Contract:** Input `pair_features` (`float32`, `[batch, 14]`, post-`StandardScaler`) -> Output continuous score `[batch, 1]` clipped to `[0.0, 1.0]`.

## Verified Performance
* **Held-Out Test (`n=3,583` pairs, `1,218` candidates):** RMSE `0.0203` (95% CI `0.0194–0.0211`), MAE `0.0147`, R² `0.6924`, Spearman `0.8106`, Pearson `0.8344`.
* **ONNX CPU Parity:** IR=10, Opset=17, `max_abs_diff = 5.96e-8` (`passed: true`), median regressor latency `0.0129 ms`.

## Intended Use & Restrictions (Ethics)
* **Intended Use:** Applicant self-check assistant and career coaching tool to map skill and keyword gaps.
* **Out-of-Scope & Restrictions:** Must **NOT** be used for automated hiring, screening, ranking, or candidate rejection. Public training corpora may contain historical biases.
