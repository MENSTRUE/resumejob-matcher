# Keterbatasan & Batas Klaim Ilmiah

1. **Rentang Target Sempit:** Pada dataset training, `final_score` terkonsentrasi di sekitar `0.585 ± 0.036`, sehingga perbedaan skor absolut tampak kecil meski korelasi peringkat (`Spearman 0.8106`) kuat.
2. **Kamus Skill Terbatas:** Ekstraktor *skill* otomatis di `backend/app/inference/skills.py` berfokus pada domain teknologi, data, dan produk; bidang non-IT (hukum, medis, manufaktur) perlu perluasan leksikon atau input `cv_skills`/`job_skills` eksplisit.
3. **Bahasa & Panjang Teks:** Input embedding dipotong pada 1.200 karakter pertama dan korpus training berbahasa Inggris.
4. **Batas Klaim Etis:** Bukan pengganti penilaian rekruter dan tidak boleh dipakai untuk menyaring kandidat secara otomatis.
