# Metodologi & Pipeline

## 1. Dense Sentence Embeddings
Menggunakan `sentence-transformers/all-MiniLM-L6-v2` (vektor ternormalisasi L2) untuk menghitung:
* `sbert_cosine`: dot-product embedding teks CV vs deskripsi pekerjaan (dipotong maks 1.200 karakter).
* `title_sbert_cosine`: dot-product embedding `target_position` vs `job_title`.

## 2. Representasi Leksikal & Laten (Zero-Leakage)
* `TfidfVectorizer(max_features=15000, ngram_range=(1, 2), sublinear_tf=True, stop_words="english")` di-fit **hanya pada korpus `train`**.
* `TruncatedSVD(n_components=128, random_state=42)` di-fit **hanya pada TF-IDF `train`**.

## 3. Rekayasa 14 Fitur Pairwise
14 fitur (`sbert_cosine`, `title_sbert_cosine`, `tfidf_cosine`, `svd_cosine`, `skill_coverage`, `skill_jaccard`, `matched_skills_log`, `missing_skills_log`, `category_match`, `exp_gap`, `exp_ratio`, `edu_overlap`, `word_jaccard`, `length_ratio`) distandardisasi dengan `StandardScaler` yang di-fit **hanya pada `train`**.

## 4. Arsitektur Champion
`GradientBoostingRegressor(n_estimators=260, max_depth=5, learning_rate=0.05, subsample=0.85, random_state=42)` diekspor ke ONNX (`ir_version=10`, `opset=17`) via `skl2onnx`.
