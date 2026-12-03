import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pymongo.errors import PyMongoError

from app.core.lifespan import lifespan
from app.api.auth import router as auth_router
from app.api.interactions import router as interactions_router
from app.api.learning_paths import router as learning_paths_router
from app.api.recommendations import router as recommendations_router
from app.api.users import router as users_router
from app.routes.courses import router as courses_router
from app.routes.estudante import router as estudantes_router
from app.routes.health import router as health_router
from app.routes.questionario import router as questionario_router

logger = logging.getLogger(__name__)

api = FastAPI(
    title="Trilhas Inteligentes",
    description="Sistema de recomendação personalizada de trilhas de aprendizagem utilizando Inteligência Artificial.",
    version="1.0.0",
    lifespan=lifespan,
)

@api.exception_handler(PyMongoError)
async def mongodb_error_handler(request: Request, exc: PyMongoError) -> JSONResponse:
    logger.error("Uma operação de persistência MongoDB falhou.")
    return JSONResponse(
        status_code=503,
        content={"detail": "Serviço de persistência indisponível."},
    )


api.include_router(health_router)
api.include_router(estudantes_router)
api.include_router(questionario_router)
api.include_router(courses_router)
api.include_router(auth_router)
api.include_router(users_router)
api.include_router(interactions_router)
api.include_router(recommendations_router)
api.include_router(learning_paths_router)

# CORS permissivo para o protótipo local. Envolvendo a aplicação inteira,
# também adiciona os cabeçalhos nas respostas de erro geradas pelo FastAPI.
app = CORSMiddleware(
    app=api,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
