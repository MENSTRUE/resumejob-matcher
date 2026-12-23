# Notebooks — Reproducible Kaggle Experiment

Folder ini berisi notebook eksperimen asli:
* **`day68_resumejob_matcher.ipynb`** — Pipeline lengkap Day 68 (audit dataset, *GroupShuffleSplit* `candidate_id`, encoding `all-MiniLM-L6-v2`, TF-IDF/SVD + 14 fitur, pelatihan 4 model, seleksi champion di validasi, evaluasi held-out test, ekspor ONNX CPU IR=10/Opset=17, dan pembuatan SHA-256 manifest).

## Environment Eksekusi Asli
* **Platform:** Kaggle GPU (`CUDA`), Python `3.13.16`, PyTorch `2.11.0+cu130`.
* **Input Path Kaggle:** `/kaggle/input/datasets/loliwibu/day-68-dataset/day68_resumejob_matcher`.
* **Output Bundel:** `day68_resumejob_matcher_artifacts.zip` (`10.98 MB`, 22 file).
