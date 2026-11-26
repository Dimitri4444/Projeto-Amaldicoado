import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pymongo.errors import PyMongoError

from app.core.config import CORS_ORIGINS
from app.core.lifespan import lifespan
from app.api.auth import router as auth_router
from app.api.interactions import router as interactions_router
from app.api.recommendations import router as recommendations_router
from app.api.users import router as users_router
from app.routes.courses import router as courses_router
from app.routes.estudante import router as estudantes_router
from app.routes.health import router as health_router
from app.routes.questionario import router as questionario_router

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Trilhas Inteligentes",
    description="Sistema de recomendação personalizada de trilhas de aprendizagem utilizando Inteligência Artificial.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(PyMongoError)
async def mongodb_error_handler(request: Request, exc: PyMongoError) -> JSONResponse:
    logger.error("Uma operação de persistência MongoDB falhou.")
    return JSONResponse(
        status_code=503,
        content={"detail": "Serviço de persistência indisponível."},
    )


app.include_router(health_router)
app.include_router(estudantes_router)
app.include_router(questionario_router)
app.include_router(courses_router)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(interactions_router)
app.include_router(recommendations_router)
