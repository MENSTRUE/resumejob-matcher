# backend/AGENTS.md

Aturan khusus pengembangan `backend/`:
1. Pertahankan pemisahan layer: `api/routes` -> `services` -> `inference` -> `schemas`.
2. Pertahankan urutan tepat 14 fitur pada `app/inference/engine.py` agar sinkron dengan `models/text_featurizer.joblib` dan `models/resume_job_matcher.onnx`.
3. Pertahankan `scikit-learn==1.6.1` di `requirements.txt`.
4. Validasi seluruh payload melalui Pydantic v2 (`MatchRequest`) dan tolak teks kosong dengan HTTP 422.
5. Jangan menghapus field `disclaimer` pada `MatchResponse`.
6. Setiap perubahan wajib lolos `python -m pytest -v`.
