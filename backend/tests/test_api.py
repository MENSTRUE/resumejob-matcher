from fastapi.testclient import TestClient
from app.main import app


def test_health_endpoint():
    with TestClient(app) as client:
        res = client.get("/health")
        assert res.status_code == 200
        data = res.json()
        assert data["status"] == "ok"
        assert data["model_loaded"] is True
        assert data["onnx_file"] == "resume_job_matcher.onnx"
        assert data["feature_count"] == 14


def test_metrics_endpoint():
    with TestClient(app) as client:
        res = client.get("/api/v1/metrics")
        assert res.status_code == 200
        data = res.json()
        assert "test_metrics" in data
        assert "leakage_audit" in data


def test_match_strong_profile():
    with TestClient(app) as client:
        res = client.post(
            "/api/v1/match",
            json={
                "cv_text": "Machine Learning Engineer with 4 years experience in Python, PyTorch, ONNX, FastAPI, Docker, SQL, and AWS.",
                "job_text": "Looking for a Machine Learning Engineer skilled in Python, PyTorch, ONNX, FastAPI, Docker, and Kubernetes.",
                "target_position": "Machine Learning Engineer",
                "job_title": "Senior Machine Learning Engineer",
                "years_experience": 4,
                "years_required": 3,
                "cv_education": "Bachelor of Computer Science",
                "job_education": "Bachelor in Computer Science",
                "cv_category": "ENGINEERING",
                "job_category": "ENGINEERING",
            },
        )
        assert res.status_code == 200
        data = res.json()
        assert 0.0 <= data["match_score"] <= 1.0
        assert "python" in data["matched_skills"]
        assert "kubernetes" in data["missing_skills"]
        assert len(data["feature_breakdown"]) == 14
