# Models Registry — Day 68

Folder ini menyimpan seluruh artefak model asli hasil eksekusi `notebooks/day68_resumejob_matcher.ipynb` (terverifikasi SHA-256 terhadap `reports/artifact_manifest.json`).

## Inventaris Artefak & Checkpoints
| File | Peran | Detail Teknis |
| :--- | :--- | :--- |
| `resume_job_matcher.onnx` | **Model Inferensi Utama** | `GradientBoostingRegressor` (`n_estimators=260`, `max_depth=5`, `lr=0.05`, `subsample=0.85`), IR=10, Opset=17, input `pair_features` (`float32`, `[batch, 14]`), CPU median `0.0129 ms`, `max_abs_diff=5.96e-8` |
| `text_featurizer.joblib` | **Preprocessing Pipeline** | `TfidfVectorizer` (15.000 fitur, ngram 1–2), `TruncatedSVD` (128 komponen), `StandardScaler` (14 fitur), daftar `feature_names`, `embedding_model`, disimpan dengan `scikit-learn==1.6.1` |
| `gbr_regressor.joblib` | Checkpoint Sklearn Champion | Referensi `GradientBoostingRegressor` asli sebelum konversi `skl2onnx` |
| `ridge_regressor.joblib` | Model Pembanding | Ridge Regression (`alpha=1.0`) |
| `pytorch_mlp.pt` | Model Pembanding | State dict `MatcherMLP` (`14 -> 128 -> 64 -> 1`, BatchNorm1d, SiLU, Dropout) |
| `model_metadata.json` | Metadata Registry | Champion model, `embedding_model`, 14 `feature_names`, hasil validasi ONNX & held-out test |

## Urutan 14 Fitur Input (Wajib Dipertahankan)
1. `sbert_cosine` · 2. `title_sbert_cosine` · 3. `tfidf_cosine` · 4. `svd_cosine` · 5. `skill_coverage` · 6. `skill_jaccard` · 7. `matched_skills_log` · 8. `missing_skills_log` · 9. `category_match` · 10. `exp_gap` · 11. `exp_ratio` · 12. `edu_overlap` · 13. `word_jaccard` · 14. `length_ratio`.

## Cara Inferensi Tanpa Training Ulang
1. **Via API:** Jalankan `uvicorn app.main:app --port 8000` di `backend/` lalu kirim `POST /api/v1/match`.
2. **Via CLI:**
```powershell
.\backend\.venv\Scripts\python.exe scripts\match_cli.py --cv "Python PyTorch FastAPI Docker SQL" --job "Python PyTorch FastAPI Kubernetes SQL"
```

## Keterbatasan Model
* Membutuhkan `sentence-transformers/all-MiniLM-L6-v2` untuk menghitung 2 fitur pertama (`sbert_cosine` & `title_sbert_cosine`).
* Dirancang untuk teks berbahasa Inggris dengan pemotongan 1.200 karakter pertama pada *embedding*.
