# frontend/AGENTS.md

Aturan khusus pengembangan `frontend/`:
1. Dilarang membuat data *mock* di UI; semua skor dan metrik wajib diambil dari `src/services/api.ts`.
2. Pertahankan strict TypeScript (`tsconfig.json`) dan `src/vite-env.d.ts`.
3. Selalu tampilkan disclaimer bahwa aplikasi adalah alat bantu pelamar, bukan keputusan *hiring* otomatis.
4. Setiap perubahan wajib lolos `npm run build` (`tsc && vite build`).
