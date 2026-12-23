# Metodologi & Pipeline

## 1. Pembersihan Teks & Parsing Profil
* URL dihapus dan spasi berlebih dirapikan (`clean_text`).
* Daftar skill di-parse dari JSON list atau delimiter koma/titik-koma menjadi himpunan *lowercase*.
* `years_experience` dan `years_required` dikonversi numerik dan di-clip ke `[0.0, 40.0]`.

## 2. Dense Sentence Embeddings (`all-MiniLM-L6-v2`)
Menggunakan `sentence-transformers/all-MiniLM-L6-v2` dengan vektor ternormalisasi L2 (`normalize_embeddings=True`) sehingga *dot product* sama dengan *cosine similarity*:
* `sbert_cosine`: kemiripan semantik teks CV vs deskripsi pekerjaan (maks 1.200 karakter pertama).
* `title_sbert_cosine`: kemiripan semantik `target_position` vs `job_title`.

## 3. Representasi Leksikal & Laten (Zero-Leakage)
* `TfidfVectorizer(max_features=15000, ngram_range=(1, 2), sublinear_tf=True, stop_words="english")` di-`fit` **hanya pada korpus teks `train`**.
* `TruncatedSVD(n_components=128, random_state=42)` di-`fit` **hanya pada matriks TF-IDF `train`**.

## 4. Rekayasa 14 Fitur Pairwise & Standardisasi
Urutan 14 fitur: `sbert_cosine`, `title_sbert_cosine`, `tfidf_cosine`, `svd_cosine`, `skill_coverage`, `skill_jaccard`, `matched_skills_log`, `missing_skills_log`, `category_match`, `exp_gap`, `exp_ratio`, `edu_overlap`, `word_jaccard`, `length_ratio`. Seluruh fitur distandardisasi dengan `StandardScaler` yang di-`fit` **hanya pada `train`**.

## 5. Pelatihan Model & Ekspor ONNX
Empat kandidat dibandingkan: `baseline_mean`, `ridge_regressor`, `gbr_regressor`, dan `pytorch_mlp`. Champion `gbr_regressor` (`n_estimators=260`, `max_depth=5`, `lr=0.05`, `subsample=0.85`) diekspor ke ONNX (`ir_version=10`, `opset=17`) menggunakan `skl2onnx` dan diverifikasi terhadap `onnxruntime` CPU.
