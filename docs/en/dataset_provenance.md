# Dataset Provenance & Audit

## Upstream Sources
1. **`nonameee12233/job-resume-matching`** — https://huggingface.co/datasets/nonameee12233/job-resume-matching  
   Provides `cv.csv`, `job.csv`, and `matches.csv` with candidate profiles, job postings, and match scores (`final_score`, `label_strength`).
2. **`ThanuraRukshan/resume-score-details`** — https://huggingface.co/datasets/ThanuraRukshan/resume-score-details  
   Included as `resume_score_details.jsonl` in the Kaggle bundle and audited in `reports/auxiliary_sources_audit.json`, but excluded from the primary regression split.

## Storage & Re-Acquisition
* **Kaggle Input Path:** `/kaggle/input/datasets/loliwibu/day-68-dataset/day68_resumejob_matcher`
* **Git Policy:** Raw datasets are excluded from Git (`datasets/` is not created). Re-acquire directly from the Hugging Face URLs above.
* **Licensing:** Review each upstream Hugging Face dataset card prior to commercial use *(not verified for commercial redistribution)*.

## Cleanliness & Zero-Leakage Audit
* Total samples used: **24,000 pairs** (`8,119` unique candidates, `1,078` unique jobs).
* Split: `GroupShuffleSplit` by `candidate_id` (`train=16,682`, `val=3,735`, `test=3,583`), with **`cross_split_candidate_overlap = 0`** (`verified_disjoint: true`).
