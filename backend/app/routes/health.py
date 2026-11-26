from fastapi import APIRouter

router = APIRouter(tags=["Status"])


@router.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo ao sistema Trilhas Inteligentes!",
        "status": "online",
    }


@router.get("/health")
def verificar_status():
    return {
        "sistema": "Trilhas Inteligentes",
        "status": "funcionando",
    }
