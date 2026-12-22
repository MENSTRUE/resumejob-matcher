from fastapi import APIRouter, HTTPException, Request
from app.schemas.match import MatchRequest, MatchResponse

router = APIRouter(prefix="/api/v1", tags=["Resume-Job Matching"])


@router.post("/match", response_model=MatchResponse)
def match_resume_job(payload: MatchRequest, request: Request) -> MatchResponse:
    if not payload.cv_text.strip() or not payload.job_text.strip():
        raise HTTPException(status_code=422, detail="CV text and Job description cannot be empty.")
    result = request.app.state.service.evaluate(payload.model_dump())
    return MatchResponse(**result)
