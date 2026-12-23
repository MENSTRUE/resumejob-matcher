# Troubleshooting

| Masalah | Penyebab | Solusi |
| :--- | :--- | :--- |
| Badge `API Offline` padahal tombol Analyze bekerja | Frontend dibuka sebelum FastAPI selesai memuat `all-MiniLM-L6-v2` | Tekan `F5` (Refresh) di browser setelah log Uvicorn menunjukkan `Application startup complete` |
| `UserWarning` symlink `huggingface_hub` di Windows | Windows default tidak mengaktifkan Developer Mode symlink | Aman diabaikan; atau set `$env:HF_HUB_DISABLE_SYMLINKS_WARNING="1"` |
| `InconsistentVersionWarning` sklearn | Versi lokal berbeda dari `1.6.1` | Jalankan `pip install scikit-learn==1.6.1` di `.venv` backend |
| Error `TS2339` pada `import.meta.env` | File `src/vite-env.d.ts` hilang | Pastikan `frontend/src/vite-env.d.ts` berisi `/// <reference types="vite/client" />` |
