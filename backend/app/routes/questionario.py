from fastapi import APIRouter
from app.models.questionario import RespostasQuestionario

router = APIRouter(
    prefix="/questionario",
    tags=["Questionário"]
)


@router.post("/responder")
def receber_respostas(respostas: RespostasQuestionario):

    return {
        "mensagem": "Questionário recebido com sucesso!",
        "status": "aguardando_analise",
        "respostas": respostas.model_dump()
    }
