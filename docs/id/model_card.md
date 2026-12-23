# Model Card — ResumeJob Matcher v2 (`gbr_regressor` ONNX)

## Ringkasan Model
* **Nama Artefak:** `models/resume_job_matcher.onnx` (ekspor dari `GradientBoostingRegressor`).
* **Encoder Pendukung:** `sentence-transformers/all-MiniLM-L6-v2` + `models/text_featurizer.joblib` (`scikit-learn==1.6.1`).
* **Tugas:** Regresi skor kecocokan CV terhadap deskripsi pekerjaan pada skala `[0.0, 1.0]`.
* **Kontrak Input/Output:** Input `pair_features` (`float32`, `[batch, 14]`, telah di-`StandardScaler`) -> Output skor kontinu `[batch, 1]` yang di-clip ke `[0.0, 1.0]`.

## Performa Terverifikasi
* **Held-Out Test (`n=3.583` pasangan, `1.218` kandidat):** RMSE `0.0203` (95% CI `0.0194–0.0211`), MAE `0.0147`, R² `0.6924`, Spearman `0.8106`, Pearson `0.8344`.
* **Paritas ONNX CPU:** IR=10, Opset=17, `max_abs_diff = 5.96e-8` (`passed: true`), median latensi regressor `0.0129 ms`.

## Penggunaan yang Dimaksud & Larangan (Etika)
* **Intended Use:** Alat bantu *self-check* pelamar kerja dan *career coaching* untuk memetakan gap *skill* & kata kunci.
* **Out-of-Scope & Larangan:** **DILARANG** digunakan untuk seleksi, pemeringkatan, atau penolakan kandidat secara otomatis (*automated hiring/ATS filtering*). Model berpotensi mewarisi bias dari data pelatihan publik.
