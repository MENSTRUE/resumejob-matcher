# Experiments & Champion Selection

## Experiment Configuration
* `SEED = 42`, Kaggle GPU (`Python 3.13.16`, `PyTorch 2.11.0+cu130`).
* Encoding 8,119 CVs, 1,078 Jobs, and 692 Titles with `all-MiniLM-L6-v2` completed in `29.7s`.

## Validation Comparison (`n = 3,735` pairs, `1,218` candidates)
| Model | Trainable | RMSE ↓ | MAE ↓ | R² ↑ | Spearman ↑ | Pearson ↑ |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| `gbr_regressor` | Yes | **0.021625** | **0.015442** | **0.663455** | **0.805160** | **0.817366** |
| `pytorch_mlp` | Yes | 0.025000 | 0.018775 | 0.550227 | 0.715579 | 0.742401 |
| `ridge_regressor` | Yes | 0.027959 | 0.021564 | 0.437442 | 0.626232 | 0.661920 |
| `baseline_mean` | No | 0.037287 | 0.028371 | -0.000549 | 0.000000 | 0.000000 |

## Champion Selection Logic
`gbr_regressor` was locked strictly on lowest Validation RMSE (`0.021625`), outperforming `pytorch_mlp` (`0.025000`) and `ridge_regressor` (`0.027959`) by better capturing non-linear interactions across the 14 semantic and profile features.
