# AGENTS.md — Operational Engineering Rules (Day 68: ResumeJob Matcher v2)

Dokumen ini adalah panduan operasional wajib bagi setiap AI coding agent yang memodifikasi kode, artefak, atau dokumentasi pada repository `resumejob-matcher`.

## 1. Project Context & Objectives
* **Tujuan:** Menyediakan alat bantu *self-check* kecocokan CV vs deskripsi pekerjaan menggunakan `all-MiniLM-L6-v2` + 14 fitur *pairwise* + `models/resume_job_matcher.onnx` (CPU).
* **Batas Etis:** Sistem ini adalah alat bantu pelamar, **bukan** sistem seleksi atau penolakan kandidat otomatis.

## 2. Source-of-Truth Priority
1. Artefak eksperimen aktual di `models/` dan `reports/` (`test_metrics.json`, `validation_selection.json`, `onnx_validation.json`, `leakage_audit.json`, `artifact_manifest.json`).
2. Kode sumber aktual di `backend/app/`, `frontend/src/`, `scripts/`, dan `notebooks/day68_resumejob_matcher.ipynb`.
3. `README.md` root, `docs/id/`, dan `docs/en/`.
4. Jangan pernah mengutamakan asumsi atau ringkasan lama di atas isi file aktual di repository.

## 3. Filesystem Invariants (FIXED STANDARD)
* **DILARANG** menghapus atau mengganti nama folder utama: `notebooks/`, `models/`, `reports/`, `assets/`, `backend/`, `frontend/`, `docs/`, `scripts/`.
* **DILARANG** membuat folder `datasets/` di root repository.
* **DILARANG** membuat file kode kosong hanya demi memenuhi tampilan struktur; gunakan `.gitkeep` untuk folder kosong yang perlu dilacak Git.

## 4. Before — Now — Next Guardrails
* **Before:** Pencocokan manual tanpa embeddings & group split.
* **Now (Verified):** 24k pasangan (`0` overlap kandidat), GBR ONNX CPU (`0.0129 ms`, R² `0.6924`, Spearman `0.8106`), FastAPI (`pytest` 3/3 PASSED), React/TS/Tailwind (`npm run build` PASSED), CLI & screenshot nyata tersedia.
* **Next (Planned):** Parser PDF/DOCX, perluasan leksikon non-IT, kuantisasi ONNX SBERT, uji Playwright, Docker. Jangan tandai item *Next* sebagai selesai sebelum ada bukti pengujian.

## 5. Dataset, Model & Leakage Integrity
* Jangan memodifikasi atau menimpa `models/resume_job_matcher.onnx` atau `models/text_featurizer.joblib` tanpa permintaan eksplisit dan pembaruan `reports/artifact_manifest.json` (SHA-256).
* Pertahankan urutan tepat 14 fitur input pada `backend/app/inference/engine.py`.
* Pertahankan `scikit-learn==1.6.1` di `backend/requirements.txt` selama `text_featurizer.joblib` belum dilatih ulang.
* Pertahankan `GroupShuffleSplit` berbasis `candidate_id` pada setiap eksperimen lanjutan.

## 6. Scientific Integrity & Asset Rules
* Selalu bedakan **Validation** (`RMSE 0.0216`, `R² 0.6635`) vs **Held-Out Test** (`RMSE 0.0203`, `R² 0.6924`, `Spearman 0.8106`).
* Selalu bedakan latensi **ONNX regressor saja** (`0.0129 ms`) vs **end-to-end API dengan SBERT CPU** (`~204 ms`).
* **DILARANG** mengarang metrik, grafik, contoh prediksi fiktif, atau tautan gambar yang tidak ada di `assets/`.

## 7. Coding, API, Security & Testing Standards
* **Backend (`backend/AGENTS.md`):** FastAPI modular, Pydantic v2, validasi input ketat (HTTP 422 untuk input kosong), tanpa penyimpanan data CV ke disk/DB. Wajib lulus `python -m pytest -v`.
* **Frontend (`frontend/AGENTS.md`):** React 18 + strict TypeScript + Vite + Tailwind CSS. Wajib terhubung ke API nyata, menangani state *loading/error/empty*, dan lulus `npm run build`.
* **Dokumentasi Bilingual:** Setiap perubahan pada API, model, fitur, atau aset wajib disinkronkan secara setara ke `README.md`, `docs/id/`, `docs/en/`, dan README komponen terkait.

## 8. Git Hygiene, Prohibited Actions & Definition of Done
* Gunakan Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
* **Prohibited Actions:** Menghapus `reports/`, menambahkan folder `datasets/`, menghapus disclaimer etika, mengklaim fitur berjalan tanpa tes.
* **Change Checklist / Definition of Done:**
  - [ ] Kode backend lolos `python -m pytest -v`
  - [ ] Kode frontend lolos `npm run build`
  - [ ] Semua tautan relatif & gambar di Markdown terverifikasi ada
  - [ ] `docs/id/` dan `docs/en/` memiliki cakupan setara
  - [ ] Tidak ada klaim yang melampaui bukti aktual
