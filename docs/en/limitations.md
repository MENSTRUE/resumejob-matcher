# Limitations & Scientific Claim Boundaries

1. **Narrow Target Distribution:** Upstream `final_score` concentrates around `0.585 ± 0.036`, making raw percentage differences appear narrow despite strong rank correlation (`Spearman 0.8106`).
2. **Skill Lexicon Scope:** Automatic extraction in `backend/app/inference/skills.py` targets tech, data, and product domains; non-tech industries require lexicon expansion or explicit `cv_skills`/`job_skills`.
3. **Language & Truncation:** Dense embeddings truncate inputs at 1,200 characters and training data is predominantly English.
4. **Ethical Boundary:** Designed strictly as an applicant self-check assistant, never for automated hiring decisions.
