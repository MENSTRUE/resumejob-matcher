# Reproducibility, Backup & Disaster Recovery

## 1. Standar Reproducibility
* **Global Seed:** `42` (`random`, `numpy`, `torch`, `PYTHONHASHSEED`).
* **Pin Dependensi Kritis:** `scikit-learn==1.6.1` wajib terpasang di `backend/.venv` agar `models/text_featurizer.joblib` terbaca identik tanpa drift versi.
* **Verifikasi Checksum:** Seluruh 21 artefak model, laporan, dan plot memiliki hash SHA-256 pada `reports/artifact_manifest.json`.

## 2. Panduan Backup & Disaster Recovery
1. **Jika Artefak Model Lokal Hilang/Rusak:**
   * Opsi A (Cepat): `git checkout -- models/ reports/ assets/` atau clone ulang repository `https://github.com/MENSTRUE/resumejob-matcher.git`.
   * Opsi B (Re-train Penuh): Unduh 2 dataset publik Hugging Face pada [dataset_provenance.md](dataset_provenance.md), lalu jalankan `notebooks/day68_resumejob_matcher.ipynb` dengan `SEED=42`.
2. **Verifikasi Integritas Pasca-Pemulihan:** Bandingkan SHA-256 seluruh file di `models/` dan `reports/` terhadap `reports/artifact_manifest.json`.
3. **Verifikasi Fungsional:** Jalankan `python -m pytest -v` di `backend/` dan `npm run build` di `frontend/`.
