from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.estudante import router as estudantes_router
from app.routes.questionario import router as questionario_router

app = FastAPI(
    title="Trilhas Inteligentes",
    description="Sistema de recomendação personalizada de trilhas de aprendizagem utilizando Inteligência Artificial.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo ao sistema Trilhas Inteligentes!",
        "status": "online",
    }


@app.get("/health")
def verificar_status():
    return {
        "sistema": "Trilhas Inteligentes",
        "status": "funcionando",
    }


app.include_router(estudantes_router)
app.include_router(questionario_router)
