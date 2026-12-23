# Methodology & Pipeline

## 1. Text Cleaning & Profile Parsing
* Strips URLs and normalizes whitespace (`clean_text`).
* Parses skill lists from JSON arrays or delimited strings into lowercase sets.
* Converts `years_experience` and `years_required` to numeric values clipped to `[0.0, 40.0]`.

## 2. Dense Sentence Embeddings (`all-MiniLM-L6-v2`)
Uses `sentence-transformers/all-MiniLM-L6-v2` with L2-normalized vectors (`normalize_embeddings=True`) so dot product equals cosine similarity:
* `sbert_cosine`: semantic similarity between CV text and job description (first 1,200 chars).
* `title_sbert_cosine`: semantic similarity between `target_position` and `job_title`.

## 3. Lexical & Latent Representations (Zero-Leakage)
* `TfidfVectorizer(max_features=15000, ngram_range=(1, 2), sublinear_tf=True, stop_words="english")` fit **strictly on `train`**.
* `TruncatedSVD(n_components=128, random_state=42)` fit **strictly on `train` TF-IDF**.

## 4. 14 Pairwise Features & Scaling
Feature order: `sbert_cosine`, `title_sbert_cosine`, `tfidf_cosine`, `svd_cosine`, `skill_coverage`, `skill_jaccard`, `matched_skills_log`, `missing_skills_log`, `category_match`, `exp_gap`, `exp_ratio`, `edu_overlap`, `word_jaccard`, `length_ratio`. Standardized with `StandardScaler` fit **strictly on `train`**.

## 5. Model Training & ONNX Export
Compares `baseline_mean`, `ridge_regressor`, `gbr_regressor`, and `pytorch_mlp`. Champion `gbr_regressor` (`n_estimators=260`, `max_depth=5`, `lr=0.05`, `subsample=0.85`) is exported to ONNX (`ir_version=10`, `opset=17`) via `skl2onnx` and verified on `onnxruntime` CPU.
