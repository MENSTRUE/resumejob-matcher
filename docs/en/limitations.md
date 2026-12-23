# Limitations & Scientific Claim Boundaries

1. **Narrow Target Range:** Upstream `final_score` clusters around `0.585 ± 0.036`, making raw percentage swings look narrow despite strong rank correlation (`Spearman 0.8106`).
2. **Skill Lexicon Scope:** `KNOWN_SKILLS` in `backend/app/inference/skills.py` focuses on tech, data, and product domains; non-tech fields require lexicon expansion or explicit `cv_skills`/`job_skills` inputs via the API.
3. **Language & Truncation:** `all-MiniLM-L6-v2` truncates inputs at 1,200 characters and training data is predominantly English.
4. **End-to-End vs Regressor Latency:** `0.0129 ms` measures only the ONNX GBR regressor; total CPU API latency is `~204 ms` due to encoding 4 text segments with `all-MiniLM-L6-v2`.
5. **Ethical Claim Boundary:** Research prototype for applicant self-checking; not validated for automated recruitment decisions.
