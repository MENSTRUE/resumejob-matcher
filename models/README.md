# Models Registry — Day 68

Artefak model asli hasil eksekusi `notebooks/day68_resumejob_matcher.ipynb` (terverifikasi SHA-256 terhadap `reports/artifact_manifest.json`).

## Inventaris Artefak
| File | Peran | Detail Teknis |
| :--- | :--- | :--- |
| `resume_job_matcher.onnx` | **Model Inferensi Utama** | `GradientBoostingRegressor` (`n_estimators=260`, `max_depth=5`, `lr=0.05`, `subsample=0.85`), IR=10, Opset=17, input `pair_features` (`[batch, 14]`), CPU median `0.0129 ms`, `max_abs_diff=5.96e-8` |
| `text_featurizer.joblib` | **Preprocessing Pipeline** | `TfidfVectorizer` (15k), `TruncatedSVD` (128), `StandardScaler` (14 fitur), daftar `feature_names`, disimpan dengan `scikit-learn==1.6.1` |
| `gbr_regressor.joblib` | Checkpoint Sklearn Champion | Referensi `GradientBoostingRegressor` asli sebelum ekspor ONNX |
| `ridge_regressor.joblib` | Model Pembanding | Ridge Regression (`alpha=1.0`) |
| `pytorch_mlp.pt` | Model Pembanding | State dict `MatcherMLP` (`14 -> 128 -> 64 -> 1`) |
| `model_metadata.json` | Metadata | Champion model, `embedding_model`, 14 `feature_names`, metrik ONNX & test |

## Urutan 14 Fitur Input (Wajib Dipertahankan)
`sbert_cosine`, `title_sbert_cosine`, `tfidf_cosine`, `svd_cosine`, `skill_coverage`, `skill_jaccard`, `matched_skills_log`, `missing_skills_log`, `category_match`, `exp_gap`, `exp_ratio`, `edu_overlap`, `word_jaccard`, `length_ratio`.

## Cara Inferensi Tanpa Training Ulang
```powershell
.\backend\.venv\Scripts\python.exe scripts\match_cli.py --cv "Python PyTorch FastAPI Docker SQL" --job "Python PyTorch FastAPI Kubernetes SQL"
```
