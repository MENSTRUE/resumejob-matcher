# Troubleshooting

| Masalah | Penyebab | Solusi | Verifikasi |
| :--- | :--- | :--- | :--- |
| Badge `API Offline` padahal tombol Analyze berjalan | Browser dibuka sebelum FastAPI selesai memuat `all-MiniLM-L6-v2` | Tekan `F5` (Refresh) setelah log Uvicorn menampilkan `Application startup complete` | Badge berubah hijau `ONNX Ready · gbr_regressor` & 3 kartu metrik muncul |
| `UserWarning` symlink `huggingface_hub` di Windows | Developer Mode symlink Windows tidak aktif | Aman diabaikan, atau set `$env:HF_HUB_DISABLE_SYMLINKS_WARNING="1"` | Warning tidak muncul lagi saat run |
| `InconsistentVersionWarning` sklearn | Versi lokal berbeda dari `1.6.1` | Jalankan `pip install scikit-learn==1.6.1` di `backend/.venv` | `python -m pytest -v` bebas warning sklearn |
| Error `TS2339` pada `import.meta.env` | File `frontend/src/vite-env.d.ts` hilang | Buat `src/vite-env.d.ts` berisi `/// <reference types="vite/client" />` | `npm run build` selesai tanpa error TS |
