# Reproducibility, Backup & Disaster Recovery

## Reproducibility
* **Global Seed:** `42` (`random`, `numpy`, `torch`, `PYTHONHASHSEED`).
* **Pinned Dependency:** `scikit-learn==1.6.1` in `backend/requirements.txt` matches `models/text_featurizer.joblib`.
* **Integrity Verification:** All artifacts in `models/`, `reports/`, and `assets/` are SHA-256 hashed in `reports/artifact_manifest.json`.

## Backup & Disaster Recovery
1. **Artifact Recovery:** Re-run `notebooks/day68_resumejob_matcher.ipynb` on the public datasets listed in [dataset_provenance.md](dataset_provenance.md).
2. **Post-Recovery Audit:** Verify SHA-256 hashes against `reports/artifact_manifest.json`.
3. **Application Verification:** Run `python -m pytest -v` in `backend/` and `npm run build` in `frontend/`.
