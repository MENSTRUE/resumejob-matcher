# Troubleshooting

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| `API Offline` badge while Analyze works | Frontend opened before FastAPI finished loading `all-MiniLM-L6-v2` | Press `F5` (Refresh) once Uvicorn logs `Application startup complete` |
| Windows `huggingface_hub` symlink `UserWarning` | Developer Mode symlinks disabled by default on Windows | Safe to ignore, or set `$env:HF_HUB_DISABLE_SYMLINKS_WARNING="1"` |
| `InconsistentVersionWarning` on sklearn | Local version differs from `1.6.1` | Run `pip install scikit-learn==1.6.1` in backend `.venv` |
| `TS2339` error on `import.meta.env` | Missing `src/vite-env.d.ts` | Ensure `frontend/src/vite-env.d.ts` contains `/// <reference types="vite/client" />` |
