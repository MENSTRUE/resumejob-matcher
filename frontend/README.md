# Frontend — ResumeJob Matcher Studio v2 (React + TS + Tailwind)

Antarmuka web interaktif berbasis **React 18, TypeScript (strict), Vite, dan Tailwind CSS** yang terhubung langsung ke Backend FastAPI (`http://127.0.0.1:8000`).

## Arsitektur Komponen
* `src/pages/HomePage.tsx`: Halaman utama yang menghubungkan `Navbar`, `MetricsBar`, banner error, dan `MatchStudio`.
* `src/hooks/useMatcher.ts`: Custom hook untuk memuat `/health` & `/api/v1/metrics` serta mengelola state *loading*, *error*, dan hasil inferensi `POST /api/v1/match`.
* `src/services/api.ts`: Klien HTTP `fetch` menuju `VITE_API_BASE_URL` (default `http://127.0.0.1:8000`).
* `src/components/Navbar.tsx`: Menampilkan identitas proyek, status koneksi ONNX (`ONNX Ready · gbr_regressor` / `API Offline`), dan indikator `CPU Runtime`.
* `src/components/MetricsBar.tsx`: Menampilkan 3 kartu bukti ilmiah nyata dari backend (Held-Out Test R²/Spearman/RMSE, Zero-Leakage Group Split, ONNX CPU Parity).
* `src/components/MatchStudio.tsx`: Form CV & Deskripsi Pekerjaan, 2 preset cepat (*ML Engineer Strong Match* & *Career Switch Skill Gap*), daftar *Matched Skills*, *Missing Keywords*, *feature breakdown*, rekomendasi penyesuaian CV, disclaimer etika, dan tombol **Export JSON Report**.

## Setup, Build & Run (PowerShell)
```powershell
Set-Location "D:\porto\100 day\day 68\frontend"
npm install
npm run build
npm run dev
```

## Keterbatasan UX & Pengujian
* Jika browser dibuka sebelum FastAPI selesai memuat `all-MiniLM-L6-v2`, tekan `F5` (Refresh) setelah backend siap agar status & kartu metrik termuat.
* Pengujian build TypeScript/Vite (`npm run build`) sudah terverifikasi; pengujian unit/E2E UI (Vitest/Playwright) masih *planned*.
