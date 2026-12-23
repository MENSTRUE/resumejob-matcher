# Model Card — ResumeJob Matcher v2 (`gbr_regressor` ONNX)

* **Artefak Model:** `models/resume_job_matcher.onnx` (ekspor dari `GradientBoostingRegressor`).
* **Encoder Pendukung:** `sentence-transformers/all-MiniLM-L6-v2` + `models/text_featurizer.joblib`.
* **Tugas:** Regresi skor kecocokan CV terhadap deskripsi pekerjaan (`0.0 – 1.0`).
* **Input:** Tensor `float32` `pair_features` berdimensi `[batch, 14]` (sudah di-`StandardScaler`).
* **Output:** Skor prediksi kontinu `[batch, 1]` yang di-clip ke `[0.0, 1.0]`.
* **Performa Held-Out Test (`n=3.583`):** RMSE `0.0203` (95% CI `0.0194–0.0211`), MAE `0.0147`, R² `0.6924`, Spearman `0.8106`, Pearson `0.8344`.
* **Paritas ONNX CPU:** IR=10, Opset=17, `max_abs_diff=5.96e-8`, median `0.0129 ms`.
* **Intended Use:** Alat bantu refleksi pelamar kerja untuk memetakan gap *skill* & kata kunci.
* **Restrictions (Etika):** Dilarang dipakai sebagai sistem seleksi/penolakan kandidat otomatis (*automated hiring decision*).
