# Keterbatasan & Batas Klaim Ilmiah

1. **Rentang Skor Target Sempit:** Pada dataset hulu, `final_score` terkonsentrasi di sekitar `0.585 ± 0.036`, sehingga perubahan skor absolut terlihat sempit meski korelasi peringkat (`Spearman 0.8106`) kuat.
2. **Cakupan Kamus Skill:** `KNOWN_SKILLS` di `backend/app/inference/skills.py` berfokus pada domain teknologi, data, dan produk; bidang non-IT membutuhkan perluasan kamus atau pengiriman `cv_skills`/`job_skills` eksplisit melalui API.
3. **Bahasa & Pemotongan Teks:** Encoding `all-MiniLM-L6-v2` memotong teks pada 1.200 karakter pertama dan dilatih pada data berbahasa Inggris.
4. **Latensi End-to-End vs Regressor:** Latensi `0.0129 ms` hanya mengukur regressor ONNX; total latensi API di CPU sekitar `~204 ms` karena encoding 4 teks oleh `all-MiniLM-L6-v2`.
5. **Batas Klaim Etis:** Prototipe riset untuk pelamar kerja; tidak tervalidasi untuk keputusan rekrutmen otomatis.
