# Experiments & Champion Selection

## Experiment Configuration
* **Seed:** `42` (`random`, `numpy`, `torch`, `PYTHONHASHSEED`).
* **Kaggle Environment:** Python `3.13.16`, PyTorch `2.11.0+cu130` (CUDA GPU for SBERT encoding and MLP training).
* **SBERT Encoding Time:** 8,119 CVs, 1,078 Jobs, and 692 Titles encoded in `29.7s`.

## Validation Comparison (`n = 3,735` pairs, `1,218` candidates)
| Model | Trainable | RMSE ↓ | MAE ↓ | R² ↑ | Spearman ↑ | Pearson ↑ |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| `gbr_regressor` | Yes | **0.021625** | **0.015442** | **0.663455** | **0.805160** | **0.817366** |
| `pytorch_mlp` | Yes | 0.025000 | 0.018775 | 0.550227 | 0.715579 | 0.742401 |
| `ridge_regressor` | Yes | 0.027959 | 0.021564 | 0.437442 | 0.626232 | 0.661920 |
| `baseline_mean` | No | 0.037287 | 0.028371 | -0.000549 | 0.000000 | 0.000000 |

## Champion Selection Logic
Selection was locked strictly on **lowest Validation RMSE** (tie-breaker: highest R²) among trainable models. `gbr_regressor` outperformed `pytorch_mlp` (`-0.0034` RMSE, `+0.1132` R²) and `ridge_regressor` (`-0.0063` RMSE, `+0.2260` R²) by capturing non-linear interactions across the 14 semantic and profile features more stably.
