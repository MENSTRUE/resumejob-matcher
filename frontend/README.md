# Frontend — ResumeJob Matcher Studio v2 (React + TS + Tailwind)

Antarmuka web interaktif berbasis **React 18, TypeScript, Vite, dan Tailwind CSS** yang terhubung langsung ke Backend FastAPI (`http://127.0.0.1:8000`).

## Fitur Utama
* **Live Status & Metrics Bar (`Navbar.tsx`, `MetricsBar.tsx`):** Menampilkan status koneksi ONNX, Held-Out Test R² (`0.6924`) & Spearman (`0.8106`), Zero-Leakage Group Split (`0 Overlap`), serta ONNX CPU Parity (`0.0129 ms`).
* **Interactive Matcher (`MatchStudio.tsx`):** Form CV & Deskripsi Pekerjaan, input posisi & pengalaman, 2 preset cepat (*ML Engineer Strong Match* & *Career Switch Skill Gap*), daftar *Matched Skills*, *Missing Keywords*, *feature breakdown*, rekomendasi aksi, dan **Export JSON Report**.

## Setup, Build & Run (PowerShell)
```powershell
Set-Location "D:\porto\100 day\day 68\frontend"
npm install
npm run build
npm run dev
```

## Keterbatasan UX
* Jika browser dibuka sebelum backend selesai memuat `all-MiniLM-L6-v2`, lakukan refresh (`F5`) setelah server `:8000` siap agar badge status & metrik diperbarui.
* Belum dilengkapi pengujian UI otomatis (Vitest/Playwright masih direncanakan).
