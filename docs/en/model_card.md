# Model Card — ResumeJob Matcher v2 (`gbr_regressor` ONNX)

* **Model Artifact:** `models/resume_job_matcher.onnx` (exported from `GradientBoostingRegressor`).
* **Supporting Encoder:** `sentence-transformers/all-MiniLM-L6-v2` + `models/text_featurizer.joblib`.
* **Task:** Continuous CV-to-Job similarity score regression (`0.0 – 1.0`).
* **Input:** `float32` tensor `pair_features` of shape `[batch, 14]` (post-`StandardScaler`).
* **Output:** Predicted match score `[batch, 1]` clipped to `[0.0, 1.0]`.
* **Held-Out Test Performance (`n=3,583`):** RMSE `0.0203` (95% CI `0.0194–0.0211`), MAE `0.0147`, R² `0.6924`, Spearman `0.8106`, Pearson `0.8344`.
* **ONNX CPU Parity:** IR=10, Opset=17, `max_abs_diff=5.96e-8`, median `0.0129 ms`.
* **Intended Use:** Applicant self-check tool to identify skill gaps and missing keywords.
* **Restrictions (Ethics):** Must NOT be used for automated hiring, screening, or candidate rejection.
