"""Rotas de cadastro e login."""

from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Request, status
from pymongo.errors import DuplicateKeyError

from app.repositories.user_repository import UserRepository
from app.schemas.user import TokenResponse, UserCreate, UserLogin, UserResponse
from app.services.auth import create_access_token, hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["Autenticação"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, request: Request) -> UserResponse:
    repository = UserRepository.from_request(request)
    document = {
        "nome": user.nome,
        "email": str(user.email).lower(),
        "senha_hash": hash_password(user.senha),
        "interesses": user.interesses,
        "objetivos_aprendizagem": user.objetivos_aprendizagem,
        "criado_em": datetime.now(timezone.utc),
    }
    try:
        created = await repository.create(document)
    except DuplicateKeyError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Já existe uma conta com este e-mail.",
        ) from None
    return UserResponse.model_validate(created)


@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin, request: Request) -> TokenResponse:
    repository = UserRepository.from_request(request)
    user = await repository.get_by_email(str(credentials.email).lower())
    if user is None or not verify_password(credentials.senha, user["senha_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha inválidos.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return TokenResponse(access_token=create_access_token(str(user["_id"])))
