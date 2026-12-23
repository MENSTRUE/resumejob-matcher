# Troubleshooting

| Issue | Cause | Fix | Verification |
| :--- | :--- | :--- | :--- |
| `API Offline` badge while Analyze works | Browser opened before FastAPI finished loading `all-MiniLM-L6-v2` | Press `F5` (Refresh) once Uvicorn logs `Application startup complete` | Badge turns green `ONNX Ready · gbr_regressor` & 3 metric cards appear |
| Windows `huggingface_hub` symlink `UserWarning` | Windows Developer Mode symlinks disabled by default | Safe to ignore, or set `$env:HF_HUB_DISABLE_SYMLINKS_WARNING="1"` | Warning disappears on next run |
| `InconsistentVersionWarning` on sklearn | Local version differs from `1.6.1` | Run `pip install scikit-learn==1.6.1` in `backend/.venv` | `python -m pytest -v` runs without sklearn warnings |
| `TS2339` error on `import.meta.env` | Missing `frontend/src/vite-env.d.ts` | Create `src/vite-env.d.ts` containing `/// <reference types="vite/client" />` | `npm run build` succeeds cleanly |
