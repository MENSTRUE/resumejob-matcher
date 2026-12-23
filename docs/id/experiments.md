# Eksperimen & Seleksi Champion

## Konfigurasi Eksperimen
* `SEED = 42`, Kaggle GPU (`Python 3.13.16`, `PyTorch 2.11.0+cu130`).
* Encoding `all-MiniLM-L6-v2` pada 8.119 CV, 1.078 Job, dan 692 Title selesai dalam `29.7 detik`.

## Perbandingan Validasi (`n = 3.735` pasangan, `1.218` kandidat)
| Model | Trainable | RMSE ↓ | MAE ↓ | R² ↑ | Spearman ↑ | Pearson ↑ |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| `gbr_regressor` | Ya | **0.021625** | **0.015442** | **0.663455** | **0.805160** | **0.817366** |
| `pytorch_mlp` | Ya | 0.025000 | 0.018775 | 0.550227 | 0.715579 | 0.742401 |
| `ridge_regressor` | Ya | 0.027959 | 0.021564 | 0.437442 | 0.626232 | 0.661920 |
| `baseline_mean` | Tidak | 0.037287 | 0.028371 | -0.000549 | 0.000000 | 0.000000 |

## Logika Seleksi Champion
`gbr_regressor` dipilih murni pada Validation RMSE terendah (`0.021625`), mengungguli `pytorch_mlp` (`0.025000`) dan `ridge_regressor` (`0.027959`) karena mampu menangkap interaksi non-linear antar-fitur tabular/semantik berukuran 14 dimensi secara lebih stabil.
