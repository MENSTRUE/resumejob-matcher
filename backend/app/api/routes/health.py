from fastapi import APIRouter, Request
from app.schemas.match import HealthResponse

router = APIRouter(tags=["Health & Metadata"])


@router.get("/health", response_model=HealthResponse)
def health_check(request: Request) -> HealthResponse:
    engine = request.app.state.engine
    return HealthResponse(
        status="ok" if engine.loaded else "degraded",
        model_loaded=engine.loaded,
        champion_model=engine.champion_model,
        onnx_file=engine.onnx_path.name,
        embedding_model=engine.embedding_model_name,
        input_name=engine.input_name,
        feature_count=len(engine.feature_names),
    )


@router.get("/api/v1/metrics")
def get_metrics(request: Request) -> dict:
    return request.app.state.service.get_reports_summary()
