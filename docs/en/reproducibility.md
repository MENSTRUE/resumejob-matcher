# Reproducibility, Backup & Disaster Recovery

## 1. Reproducibility Standards
* **Global Seed:** `42` (`random`, `numpy`, `torch`, `PYTHONHASHSEED`).
* **Pinned Dependency:** `scikit-learn==1.6.1` is required in `backend/.venv` to unpickle `models/text_featurizer.joblib` without version drift.
* **Checksum Verification:** All 21 model, report, and plot artifacts are SHA-256 hashed in `reports/artifact_manifest.json`.

## 2. Backup & Disaster Recovery Guide
1. **If Local Model Artifacts Are Lost/Corrupted:**
   * Option A (Fast): `git checkout -- models/ reports/ assets/` or re-clone `https://github.com/MENSTRUE/resumejob-matcher.git`.
   * Option B (Full Re-Train): Re-acquire the 2 public Hugging Face datasets in [dataset_provenance.md](dataset_provenance.md) and execute `notebooks/day68_resumejob_matcher.ipynb` with `SEED=42`.
2. **Post-Recovery Integrity Audit:** Compare SHA-256 hashes of `models/` and `reports/` against `reports/artifact_manifest.json`.
3. **Functional Validation:** Run `python -m pytest -v` in `backend/` and `npm run build` in `frontend/`.
