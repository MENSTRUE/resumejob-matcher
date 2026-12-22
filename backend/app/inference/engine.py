import json
import re
import time
from pathlib import Path
from typing import Any, Dict, List

import joblib
import numpy as np
import onnxruntime as ort
from sentence_transformers import SentenceTransformer

from app.inference.skills import clean_text, normalize_skill_list

DISCLAIMER_TEXT = (
    "Alat bantu pelamar untuk memetakan gap CV vs deskripsi pekerjaan — "
    "bukan keputusan hiring otomatis."
)


class ResumeJobMatcherEngine:
    def __init__(self, models_dir: Path, embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2") -> None:
        self.models_dir = models_dir
        self.onnx_path = models_dir / "resume_job_matcher.onnx"
        self.featurizer_path = models_dir / "text_featurizer.joblib"
        self.metadata_path = models_dir / "model_metadata.json"
        self.embedding_model_name = embedding_model

        self.session: ort.InferenceSession | None = None
        self.sbert: SentenceTransformer | None = None
        self.tfidf = None
        self.svd = None
        self.scaler = None
        self.feature_names: List[str] = []
        self.input_name: str = "pair_features"
        self.champion_model: str = "gbr_regressor"
        self.metadata: Dict[str, Any] = {}
        self.loaded: bool = False

    def load(self) -> None:
        if not self.onnx_path.exists():
            raise FileNotFoundError(f"ONNX model not found at {self.onnx_path}")
        if not self.featurizer_path.exists():
            raise FileNotFoundError(f"Featurizer not found at {self.featurizer_path}")

        bundle = joblib.load(self.featurizer_path)
        self.tfidf = bundle["tfidf"]
        self.svd = bundle["svd"]
        self.scaler = bundle["scaler"]
        self.feature_names = list(bundle["feature_names"])
        self.embedding_model_name = bundle.get("embedding_model", self.embedding_model_name)

        if self.metadata_path.exists():
            self.metadata = json.loads(self.metadata_path.read_text(encoding="utf-8"))
            self.champion_model = self.metadata.get("champion_model", self.champion_model)

        self.sbert = SentenceTransformer(self.embedding_model_name, device="cpu")
        self.session = ort.InferenceSession(
            str(self.onnx_path),
            providers=["CPUExecutionProvider"],
        )
        self.input_name = self.session.get_inputs()[0].name
        self.loaded = True

    @staticmethod
    def _cosine_dense(a: np.ndarray, b: np.ndarray) -> float:
        denom = float(np.linalg.norm(a) * np.linalg.norm(b))
        return float(np.dot(a, b) / denom) if denom > 1e-12 else 0.0

    @staticmethod
    def _cosine_sparse(a, b) -> float:
        num = float(a.multiply(b).sum())
        da = float(np.sqrt(a.multiply(a).sum()))
        db = float(np.sqrt(b.multiply(b).sum()))
        return num / (da * db) if (da * db) > 1e-12 else 0.0

    def match(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        if not self.loaded:
            raise RuntimeError("Matcher engine is not loaded.")
        assert self.sbert is not None and self.session is not None
        assert self.tfidf is not None and self.svd is not None and self.scaler is not None

        t0 = time.perf_counter()

        cv_clean = clean_text(payload["cv_text"])
        job_clean = clean_text(payload["job_text"])
        target_pos = clean_text(payload.get("target_position", ""))
        job_title = clean_text(payload.get("job_title", ""))
        cv_edu = clean_text(payload.get("cv_education", ""))
        job_edu = clean_text(payload.get("job_education", ""))
        cv_cat = str(payload.get("cv_category", "")).strip().upper()
        job_cat = str(payload.get("job_category", "")).strip().upper()
        years_exp = float(np.clip(payload.get("years_experience", 0.0), 0.0, 40.0))
        years_req = float(np.clip(payload.get("years_required", 0.0), 0.0, 40.0))

        # 1. Dense Sentence Embeddings (all-MiniLM-L6-v2)
        embs = self.sbert.encode(
            [cv_clean[:1200], job_clean[:1200], target_pos[:1200], job_title[:1200]],
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False,
        ).astype(np.float32)
        sbert_cos = float(np.dot(embs[0], embs[1]))
        title_cos = float(np.dot(embs[2], embs[3])) if (target_pos and job_title) else sbert_cos

        # 2. TF-IDF & SVD Cosines
        cv_tf = self.tfidf.transform([cv_clean])
        jb_tf = self.tfidf.transform([job_clean])
        tf_cos = self._cosine_sparse(cv_tf, jb_tf)

        cv_sv = self.svd.transform(cv_tf)[0]
        jb_sv = self.svd.transform(jb_tf)[0]
        sv_cos = self._cosine_dense(cv_sv, jb_sv)

        # 3. Skill Overlap & Missing Keywords
        cv_skills = normalize_skill_list(payload.get("cv_skills"), cv_clean)
        job_skills = normalize_skill_list(payload.get("job_skills"), job_clean)
        s_cv, s_jb = set(cv_skills), set(job_skills)
        matched = sorted(s_cv & s_jb)
        missing = sorted(s_jb - s_cv)
        extra = sorted(s_cv - s_jb)

        union_n = len(s_cv | s_jb)
        sk_cov = len(matched) / len(s_jb) if len(s_jb) > 0 else 0.0
        sk_jac = len(matched) / union_n if union_n > 0 else 0.0
        m_log = float(np.log1p(len(matched)))
        miss_log = float(np.log1p(len(missing)))

        # 4. Structured Profile Features
        cat_match = 1.0 if (cv_cat and cv_cat == job_cat) else 0.0
        exp_gap = float(np.clip(years_exp - years_req, -15.0, 15.0))
        exp_rat = float(min(years_exp / max(years_req, 1.0), 2.0))

        e_cv = set(re.findall(r"[a-z]{3,}", cv_edu.lower()))
        e_jb = set(re.findall(r"[a-z]{3,}", job_edu.lower()))
        edu_ov = len(e_cv & e_jb) / len(e_cv | e_jb) if (e_cv | e_jb) else 0.0

        w_cv = set(re.findall(r"[a-z]{3,}", cv_clean.lower()))
        w_jb = set(re.findall(r"[a-z]{3,}", job_clean.lower()))
        w_jac = len(w_cv & w_jb) / len(w_cv | w_jb) if (w_cv | w_jb) else 0.0
        len_rat = min(len(cv_clean), len(job_clean)) / max(len(cv_clean), len(job_clean), 1)

        raw_feats = np.array([[
            sbert_cos, title_cos, tf_cos, sv_cos,
            sk_cov, sk_jac, m_log, miss_log,
            cat_match, exp_gap, exp_rat, edu_ov,
            w_jac, len_rat,
        ]], dtype=np.float32)

        scaled_feats = self.scaler.transform(raw_feats).astype(np.float32)
        pred = float(np.asarray(self.session.run(None, {self.input_name: scaled_feats})[0]).ravel()[0])
        score = float(np.clip(pred, 0.0, 1.0))
        latency_ms = (time.perf_counter() - t0) * 1000.0

        if score >= 0.62 and sk_cov >= 0.6:
            band = "strong_match"
        elif score >= 0.55:
            band = "moderate_match"
        else:
            band = "needs_tailoring"

        recs: List[str] = []
        if missing:
            top_miss = ", ".join(missing[:6])
            recs.append(f"Tambahkan bukti proyek atau pengalaman untuk keyword yang hilang: {top_miss}.")
        if exp_gap < 0:
            recs.append(f"Terdapat selisih pengalaman {abs(exp_gap):.1f} tahun; tonjolkan proyek berdampak tinggi atau magang relevan.")
        if sbert_cos < 0.50:
            recs.append("Selaraskan ringkasan profil dan istilah teknis di CV agar lebih dekat dengan bahasa deskripsi pekerjaan.")
        if not recs:
            recs.append("Profil dan kata kunci utama sudah selaras; fokuskan pada metrik pencapaian kuantitatif di CV.")

        breakdown = {name: round(float(raw_feats[0, i]), 4) for i, name in enumerate(self.feature_names)}

        return {
            "match_score": round(score, 4),
            "match_percentage": round(score * 100.0, 1),
            "match_band": band,
            "matched_skills": matched,
            "missing_skills": missing,
            "extra_cv_skills": extra,
            "skill_coverage_pct": round(sk_cov * 100.0, 1),
            "feature_breakdown": breakdown,
            "recommendations": recs,
            "latency_ms": round(latency_ms, 2),
            "model_name": self.champion_model,
            "disclaimer": DISCLAIMER_TEXT,
        }
