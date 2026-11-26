"""Rotas privadas para consulta e edição do próprio perfil."""

from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.core.security import get_current_user
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserProfileUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["Usuários"])


@router.get("/me", response_model=UserResponse)
async def get_my_profile(user: dict = Depends(get_current_user)) -> UserResponse:
    return UserResponse.model_validate(user)


@router.patch("/me", response_model=UserResponse)
async def update_my_profile(
    changes: UserProfileUpdate,
    request: Request,
    user: dict = Depends(get_current_user),
) -> UserResponse:
    fields = changes.model_dump(exclude_unset=True)
    if not fields:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Informe ao menos um campo para atualizar.",
        )
    updated = await UserRepository.from_request(request).update_profile(user["_id"], fields)
    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado.")
    return UserResponse.model_validate(updated)
