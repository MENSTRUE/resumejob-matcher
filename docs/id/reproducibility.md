# Reproducibility, Backup & Disaster Recovery

## Reproducibility
* **Global Seed:** `42` (`random`, `numpy`, `torch`, `PYTHONHASHSEED`).
* **Versi Kritis:** `scikit-learn==1.6.1` wajib dipin di `backend/requirements.txt` agar kompatibel dengan `models/text_featurizer.joblib`.
* **Verifikasi Integritas:** Seluruh artefak di `models/`, `reports/`, dan `assets/` memiliki hash SHA-256 pada `reports/artifact_manifest.json`.

## Backup & Disaster Recovery
1. **Pemulihan Artefak:** Jika file model lokal hilang, jalankan ulang `notebooks/day68_resumejob_matcher.ipynb` pada dataset publik di [dataset_provenance.md](dataset_provenance.md).
2. **Audit Pasca-Pemulihan:** Cocokkan SHA-256 artefak terhadap `reports/artifact_manifest.json`.
3. **Verifikasi Aplikasi:** Jalankan `python -m pytest -v` di `backend/` dan `npm run build` di `frontend/`.
