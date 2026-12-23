# Dataset Provenance & Audit

## Sumber Hulu Asli
1. **`nonameee12233/job-resume-matching`** — https://huggingface.co/datasets/nonameee12233/job-resume-matching  
   Menyediakan `cv.csv`, `job.csv`, dan `matches.csv` dengan kolom profil kandidat, lowongan, dan skor kecocokan (`final_score`, `label_strength`).
2. **`ThanuraRukshan/resume-score-details`** — https://huggingface.co/datasets/ThanuraRukshan/resume-score-details  
   Tersedia sebagai `resume_score_details.jsonl` di bundel Kaggle dan tercatat pada `reports/auxiliary_sources_audit.json`, namun tidak digunakan pada split regresi utama.

## Lokasi Penyimpanan & Cara Memperoleh Kembali
* **Kaggle Dataset Input:** `/kaggle/input/datasets/loliwibu/day-68-dataset/day68_resumejob_matcher`
* **Kebijakan Git:** Folder `datasets/` tidak disimpan di GitHub. Unduh ulang langsung dari kedua URL Hugging Face di atas untuk reproduksi penuh.
* **Lisensi:** Periksa kartu dataset masing-masing di Hugging Face sebelum penggunaan komersial *(belum diverifikasi untuk komersial)*.

## Audit Kebersihan & Zero-Leakage
* Total sampel digunakan: **24.000 pasangan** (`8.119` kandidat unik, `1.078` lowongan unik).
* Split: `GroupShuffleSplit` berbasis `candidate_id` (`train=16.682`, `val=3.735`, `test=3.583`), dengan **`cross_split_candidate_overlap = 0`** (`verified_disjoint: true`).
