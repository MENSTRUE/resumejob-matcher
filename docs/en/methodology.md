# Methodology & Pipeline

## 1. Dense Sentence Embeddings
Uses `sentence-transformers/all-MiniLM-L6-v2` (L2-normalized vectors) to compute:
* `sbert_cosine`: dot-product similarity between CV text and job description (truncated at 1,200 chars).
* `title_sbert_cosine`: dot-product similarity between `target_position` and `job_title`.

## 2. Lexical & Latent Representations (Zero-Leakage)
* `TfidfVectorizer(max_features=15000, ngram_range=(1, 2), sublinear_tf=True, stop_words="english")` fit **strictly on `train`**.
* `TruncatedSVD(n_components=128, random_state=42)` fit **strictly on `train` TF-IDF**.

## 3. 14 Pairwise Features
All 14 features (`sbert_cosine`, `title_sbert_cosine`, `tfidf_cosine`, `svd_cosine`, `skill_coverage`, `skill_jaccard`, `matched_skills_log`, `missing_skills_log`, `category_match`, `exp_gap`, `exp_ratio`, `edu_overlap`, `word_jaccard`, `length_ratio`) are standardized with `StandardScaler` fit **strictly on `train`**.

## 4. Champion Architecture
`GradientBoostingRegressor(n_estimators=260, max_depth=5, learning_rate=0.05, subsample=0.85, random_state=42)` exported to ONNX (`ir_version=10`, `opset=17`) via `skl2onnx`.
