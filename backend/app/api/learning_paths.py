"""Geração e consulta de trilhas de aprendizagem do usuário autenticado."""

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Query, Request, status

from app.core.security import get_current_user
from app.repositories.course_repository import CourseRepository
from app.repositories.interaction_repository import InteractionRepository
from app.repositories.learning_path_repository import LearningPathRepository
from app.schemas.learning_path import (
    LearningPathListResponse,
    LearningPathRequest,
    LearningPathResponse,
)
from app.services.learning_path_service import generate_learning_path

router = APIRouter(prefix="/learning-paths", tags=["Trilhas de aprendizagem"])


@router.post("", response_model=LearningPathResponse, status_code=status.HTTP_201_CREATED)
async def criar_trilha(
    payload: LearningPathRequest,
    request: Request,
    user: dict = Depends(get_current_user),
) -> LearningPathResponse:
    courses = await CourseRepository.from_request(request).list_for_recommendation()
    if not courses:
        raise HTTPException(status_code=409, detail="Não há cursos no catálogo para gerar uma trilha.")

    interactions = await InteractionRepository.from_request(request).recent_for_user(user["_id"])
    try:
        generated = await generate_learning_path(
            objective=payload.objetivo.strip(),
            profile=user,
            courses=courses,
            interactions=interactions,
            limit=payload.limite_cursos,
        )
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from None

    document = {"usuario_id": user["_id"], **generated}
    saved = await LearningPathRepository.from_request(request).create(document)
    return LearningPathResponse.model_validate(saved)


@router.get("", response_model=LearningPathListResponse)
async def listar_trilhas(
    request: Request,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    user: dict = Depends(get_current_user),
) -> LearningPathListResponse:
    documents, total = await LearningPathRepository.from_request(request).list_for_user(
        user["_id"], limit=limit, offset=offset
    )
    return LearningPathListResponse(
        items=[LearningPathResponse.model_validate(document) for document in documents],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get("/{path_id}", response_model=LearningPathResponse)
async def obter_trilha(
    path_id: str,
    request: Request,
    user: dict = Depends(get_current_user),
) -> LearningPathResponse:
    if not ObjectId.is_valid(path_id):
        raise HTTPException(status_code=404, detail="Trilha não encontrada.")
    document = await LearningPathRepository.from_request(request).get_for_user(
        ObjectId(path_id), user["_id"]
    )
    if document is None:
        raise HTTPException(status_code=404, detail="Trilha não encontrada.")
    return LearningPathResponse.model_validate(document)
