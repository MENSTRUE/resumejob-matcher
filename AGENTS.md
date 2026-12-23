# AGENTS.md — Operational Engineering Rules (Day 68: ResumeJob Matcher v2)

Dokumen ini adalah kontrak operasional bagi coding agent yang bekerja pada repository `resumejob-matcher`.

## 1. Source-of-Truth Priority
1. Artefak aktual di `models/` dan `reports/` (`test_metrics.json`, `validation_selection.json`, `onnx_validation.json`, `leakage_audit.json`, `artifact_manifest.json`).
2. Kode sumber aktual di `backend/app/`, `frontend/src/`, `scripts/`, dan `notebooks/day68_resumejob_matcher.ipynb`.
3. `README.md` root serta `docs/id/` dan `docs/en/`.

## 2. Filesystem Invariants (FIXED STANDARD)
* Pertahankan folder utama: `notebooks/`, `models/`, `reports/`, `assets/`, `backend/`, `frontend/`, `docs/`, `scripts/`.
* **DILARANG** membuat folder `datasets/` di root repository.
* Jangan menimpa file di `models/` tanpa permintaan eksplisit dan pembaruan `reports/artifact_manifest.json`.

## 3. Scientific Integrity & Prohibited Actions
* **DILARANG** mengarang metrik, grafik, atau tautan screenshot yang belum ada.
* Selalu bedakan **Validation** (`RMSE=0.0216`, `R²=0.6635`) vs **Held-Out Test** (`RMSE=0.0203`, `R²=0.6924`, `Spearman=0.8106`).
* Selalu bedakan latensi **ONNX regressor saja** (`0.0129 ms`) vs **end-to-end API dengan SBERT CPU** (`~204 ms`).
* Selalu pertahankan disclaimer bahwa sistem ini adalah alat bantu pelamar, bukan sistem keputusan *hiring* otomatis.
* Jangan mengubah urutan 14 fitur pada `backend/app/inference/engine.py` atau versi `scikit-learn==1.6.1` di `backend/requirements.txt` tanpa melatih ulang `text_featurizer.joblib`.

## 4. Coding & Testing Standards
* **Backend (`backend/AGENTS.md`):** FastAPI modular, Pydantic v2, `all-MiniLM-L6-v2` + `onnxruntime` CPU. Wajib lolos `python -m pytest -v`.
* **Frontend (`frontend/AGENTS.md`):** React 18 + TypeScript strict + Vite + Tailwind CSS. Wajib lolos `npm run build`.
* **Dokumentasi:** Perubahan pada API, fitur, atau model wajib disinkronkan ke `README.md`, `docs/id/`, dan `docs/en/` secara setara.

## 5. Git Hygiene & Definition of Done
* Gunakan Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
* Tugas selesai hanya jika kode teruji (`pytest` & `npm run build`), tautan relatif valid, dan tidak ada klaim tanpa bukti.
