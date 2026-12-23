# Evaluasi & Analisis Kesalahan

## Evaluasi Final Held-Out Test (`n = 3.583` pasangan, `1.218` kandidat)
* **RMSE:** `0.0203` (95% Bootstrap CI, 500 resample: `0.0194 – 0.0211`)
* **MAE:** `0.0147`
* **R²:** `0.6924`
* **Spearman Rank Correlation:** `0.8106`
* **Pearson Correlation:** `0.8344`

## Interpretasi & Analisis Error
Performa pada held-out test (`RMSE 0.0203`, `R² 0.6924`) konsisten dan sedikit lebih baik dibandingkan validasi (`RMSE 0.0216`, `R² 0.6635`), menandakan tidak terjadi *overfitting* pada kandidat baru (*unseen candidates*). 25 pasangan dengan *absolute error* terbesar diarsipkan pada `reports/test_errors_top.csv` untuk inspeksi kasus ekstrem (mis. deskripsi pekerjaan yang sangat pendek atau daftar skill tidak terstruktur).
