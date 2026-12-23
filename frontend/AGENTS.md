# frontend/AGENTS.md

Aturan khusus pengembangan `frontend/`:
1. Dilarang membuat data *mock* atau prediksi palsu; seluruh hasil wajib diambil dari `src/services/api.ts`.
2. Pertahankan strict TypeScript (`tsconfig.json`) dan `src/vite-env.d.ts`.
3. Pastikan state *loading*, *error*, dan *empty* selalu ditangani dengan jelas.
4. Pertahankan tampilan disclaimer bahwa aplikasi adalah alat bantu pelamar, bukan keputusan *hiring* otomatis.
5. Setiap perubahan wajib lolos `npm run build` (`tsc && vite build`).
