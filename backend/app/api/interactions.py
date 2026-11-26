"""Registro de eventos de aprendizagem associados ao usuário autenticado."""

from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.core.security import get_current_user
from app.repositories.course_repository import CourseRepository
from app.repositories.mongo_repository import MongoRepository
from app.schemas.interaction import InteractionCreate, InteractionResponse

router = APIRouter(tags=["Interações"])


@router.post(
    "/interactions",
    response_model=InteractionResponse,
    status_code=status.HTTP_201_CREATED,
)
async def registrar_interacao(
    interaction: InteractionCreate,
    request: Request,
    user: dict = Depends(get_current_user),
) -> InteractionResponse:
    course_id = ObjectId(interaction.curso_id)
    course = await CourseRepository.from_request(request).get_by_id(course_id)
    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Curso não encontrado.",
        )

    occurred_at = datetime.now(timezone.utc)
    document = {
        "usuario_id": user["_id"],
        "curso_id": course_id,
        "tipo": interaction.tipo.value,
        "ocorrido_em": occurred_at,
    }
    interaction_id = await MongoRepository.from_request(request, "interactions").insert_one(document)
    return InteractionResponse.model_validate(
        {
            "_id": interaction_id,
            "curso_id": course_id,
            "tipo": interaction.tipo,
            "ocorrido_em": occurred_at,
        }
    )
