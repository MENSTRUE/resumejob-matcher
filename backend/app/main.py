from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.health import router as health_router
from app.api.routes.match import router as match_router
from app.core.config import settings
from app.inference.engine import ResumeJobMatcherEngine
from app.services.match_service import MatchService


@asynccontextmanager
async def lifespan(app: FastAPI):
    engine = ResumeJobMatcherEngine(settings.resolved_models_dir, settings.embedding_model)
    engine.load()
    app.state.engine = engine
    app.state.service = MatchService(engine, settings.resolved_reports_dir)
    yield


app = FastAPI(
    title=settings.app_name,
    version="2.0.0",
    description="Resume-to-Job Semantic Similarity & Skill Gap API (Day 68/100)",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(match_router)
