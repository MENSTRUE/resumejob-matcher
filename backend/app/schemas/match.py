from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class MatchRequest(BaseModel):
    cv_text: str = Field(..., min_length=10, max_length=20000, description="Candidate CV / Resume text")
    job_text: str = Field(..., min_length=10, max_length=20000, description="Job description text")
    target_position: str = Field(default="", max_length=200)
    job_title: str = Field(default="", max_length=200)
    cv_skills: Optional[List[str]] = Field(default=None, description="Optional explicit CV skills")
    job_skills: Optional[List[str]] = Field(default=None, description="Optional explicit Job skills")
    years_experience: float = Field(default=0.0, ge=0.0, le=40.0)
    years_required: float = Field(default=0.0, ge=0.0, le=40.0)
    cv_education: str = Field(default="", max_length=500)
    job_education: str = Field(default="", max_length=500)
    cv_category: str = Field(default="", max_length=100)
    job_category: str = Field(default="", max_length=100)


class MatchResponse(BaseModel):
    match_score: float
    match_percentage: float
    match_band: Literal["strong_match", "moderate_match", "needs_tailoring"]
    matched_skills: List[str]
    missing_skills: List[str]
    extra_cv_skills: List[str]
    skill_coverage_pct: float
    feature_breakdown: Dict[str, float]
    recommendations: List[str]
    latency_ms: float
    model_name: str
    disclaimer: str


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    champion_model: str
    onnx_file: str
    embedding_model: str
    input_name: str
    feature_count: int
