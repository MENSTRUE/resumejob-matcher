# Dataset Card & Provenance

## 1. Sumber Hulu Asli (Terverifikasi)
1. **`nonameee12233/job-resume-matching`**  
   * **URL:** https://huggingface.co/datasets/nonameee12233/job-resume-matching  
   * **File:** `cv.csv`, `job.csv`, `matches.csv`  
   * **Kolom Utama:** `candidate_id`, `target_position`, `resume_text`, `clean_skills`, `education_text`, `years_experience`, `inferred_category`, `job_id`, `job_title`, `job_text`, `years_required`, `category`, `final_score`, `label_strength`.  
   * **Peran:** Korpus utama eksperimen regresi (diambil sampel deterministik `max_pairs=24.000` dengan `SEED=42`).
2. **`ThanuraRukshan/resume-score-details`**  
   * **URL:** https://huggingface.co/datasets/ThanuraRukshan/resume-score-details  
   * **File:** `resume_score_details.jsonl`  
   * **Peran:** Diaudit strukturnya pada `reports/auxiliary_sources_audit.json`, tidak digabung ke split regresi utama agar definisi skor `final_score` tetap seragam.

## 2. Lokasi Penyimpanan & Cara Memperoleh Kembali
* **Kaggle Input Path:** `/kaggle/input/datasets/loliwibu/day-68-dataset/day68_resumejob_matcher`
* **Kebijakan Git:** Folder `datasets/` tidak disimpan di GitHub sesuai *Fixed Standard*.
* **Cara Memperoleh Ulang:** Unduh langsung dari kedua URL Hugging Face di atas (melalui `datasets.load_dataset` atau antarmuka web Hugging Face) lalu tempatkan di folder `day68_resumejob_matcher/` jika menjalankan notebook secara lokal.

## 3. Lisensi & Status Verifikasi
* **Lisensi Hulu:** Belum diverifikasi untuk penggunaan komersial; periksa halaman kartu dataset masing-masing di Hugging Face sebelum distribusi ulang atau penggunaan komersial.
* **Tanggal Akses:** Tidak tercatat secara eksplisit di `experiment_config.json` (eksperimen dijalankan Desember 2026).

## 4. Audit Kebersihan & Zero-Leakage
* **Volume Aktual:** `24.000` pasangan (`8.119` kandidat unik, `1.078` lowongan unik).
* **Strategi Split:** `GroupShuffleSplit` berbasis `candidate_id` (`train=16.682`, `val=3.735`, `test=3.583`).
* **Overlap Lintas Split:** **`0` (`cross_split_candidate_overlap = 0`, `verified_disjoint = true`)**.
