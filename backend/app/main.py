from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import CORS_ORIGINS
from app.routes.estudante import router as estudantes_router
from app.routes.health import router as health_router
from app.routes.questionario import router as questionario_router

app = FastAPI(
    title="Trilhas Inteligentes",
    description="Sistema de recomendação personalizada de trilhas de aprendizagem utilizando Inteligência Artificial.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(estudantes_router)
app.include_router(questionario_router)
