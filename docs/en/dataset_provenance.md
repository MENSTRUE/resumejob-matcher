# Dataset Card & Provenance

## 1. Upstream Sources (Verified)
1. **`nonameee12233/job-resume-matching`**  
   * **URL:** https://huggingface.co/datasets/nonameee12233/job-resume-matching  
   * **Files:** `cv.csv`, `job.csv`, `matches.csv`  
   * **Key Columns:** `candidate_id`, `target_position`, `resume_text`, `clean_skills`, `education_text`, `years_experience`, `inferred_category`, `job_id`, `job_title`, `job_text`, `years_required`, `category`, `final_score`, `label_strength`.  
   * **Role:** Primary regression corpus (deterministically sampled `max_pairs=24,000` with `SEED=42`).
2. **`ThanuraRukshan/resume-score-details`**  
   * **URL:** https://huggingface.co/datasets/ThanuraRukshan/resume-score-details  
   * **File:** `resume_score_details.jsonl`  
   * **Role:** Schema-audited in `reports/auxiliary_sources_audit.json`; excluded from the primary regression split to keep `final_score` semantics consistent.

## 2. Storage & Re-Acquisition
* **Kaggle Input Path:** `/kaggle/input/datasets/loliwibu/day-68-dataset/day68_resumejob_matcher`
* **Git Policy:** Raw datasets are excluded from Git (`datasets/` is not created).
* **Re-Acquisition:** Download directly from the two Hugging Face URLs above and place them in `day68_resumejob_matcher/` for local notebook reproduction.

## 3. Licensing & Verification Status
* **Upstream Licenses:** Not verified for commercial redistribution; inspect each upstream Hugging Face dataset card before commercial use.
* **Access Date:** Not explicitly recorded in `experiment_config.json` (experiment executed December 2026).

## 4. Cleanliness & Zero-Leakage Audit
* **Actual Volume:** `24,000` pairs (`8,119` unique candidates, `1,078` unique jobs).
* **Split Strategy:** `GroupShuffleSplit` by `candidate_id` (`train=16,682`, `val=3,735`, `test=3,583`).
* **Cross-Split Overlap:** **`0` (`cross_split_candidate_overlap = 0`, `verified_disjoint = true`)**.
