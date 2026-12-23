# backend/AGENTS.md

Aturan khusus pengembangan `backend/`:
1. Pertahankan pemisahan layer: `api/routes` -> `services` -> `inference` -> `schemas`.
2. Pertahankan urutan 14 fitur di `engine.py` agar 100% cocok dengan `models/text_featurizer.joblib` dan `models/resume_job_matcher.onnx`.
3. Pertahankan `scikit-learn==1.6.1` di `requirements.txt`.
4. Validasi seluruh input via Pydantic (`MatchRequest`) dan tolak teks kosong (HTTP 422).
5. Setiap perubahan wajib lolos `python -m pytest -v`.
