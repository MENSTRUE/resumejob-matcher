# Evaluasi & Analisis Kesalahan

## Evaluasi Final Held-Out Test (`n = 3.583` pasangan, `1.218` kandidat)
Champion `gbr_regressor` dievaluasi satu kali pada held-out test set:
* **RMSE:** `0.0203` (95% Bootstrap CI, 500 resample: `0.0194 – 0.0211`)
* **MAE:** `0.0147`
* **R²:** `0.6924`
* **Spearman Rank Correlation:** `0.8106`
* **Pearson Correlation:** `0.8344`

## Interpretasi & Analisis Error
1. **Generalisasi ke Kandidat Baru:** Metrik test (`RMSE 0.0203`, `R² 0.6924`) konsisten dan sedikit lebih baik dari validasi (`RMSE 0.0216`, `R² 0.6635`), membuktikan tidak ada kebocoran kandidat maupun *overfitting* parah.
2. **Distribusi Residual:** Sebagian besar kesalahan terpusat simetris di sekitar `0.0` (lihat `assets/plots/03_test_evaluation.png`).
3. **Top Errors:** 25 pasangan dengan *absolute error* terbesar diarsipkan pada `reports/test_errors_top.csv` untuk inspeksi kasus ekstrem (mis. deskripsi lowongan sangat singkat atau istilah skill non-standar).
