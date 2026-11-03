from fastapi import APIRouter
from app.models.estudante import Estudante

router = APIRouter(
    prefix="/estudantes",
    tags=["Estudantes"]
)


@router.post("/")
def cadastrar_estudante(estudante: Estudante):

    return {
        "mensagem": "Estudante recebido com sucesso!",
        "dados": estudante
    }
