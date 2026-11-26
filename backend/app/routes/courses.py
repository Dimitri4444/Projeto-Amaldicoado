"""Endpoints de consulta do catálogo de cursos."""

import re

from bson import ObjectId
from fastapi import APIRouter, HTTPException, Query, Request, status

from app.repositories.course_repository import CourseRepository
from app.schemas.course import CourseDocument, CourseLevel, CourseListResponse, CourseResponse

router = APIRouter(prefix="/courses", tags=["Cursos"])


@router.get("", response_model=CourseListResponse)
async def listar_cursos(
    request: Request,
    categoria: str | None = Query(default=None, min_length=2, max_length=80),
    nivel: CourseLevel | None = None,
    tag: list[str] | None = Query(default=None, max_length=10),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> CourseListResponse:
    tags = [value.strip().lower() for value in tag or [] if value.strip()]
    repository = CourseRepository.from_request(request)
    documents, total = await repository.list_courses(
        limit=limit,
        offset=offset,
        category=re.escape(categoria.strip()) if categoria else None,
        level=nivel,
        tags=tags,
    )
    return CourseListResponse(
        items=[CourseDocument.model_validate(document) for document in documents],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get("/{course_id}", response_model=CourseResponse)
async def obter_curso(course_id: str, request: Request) -> CourseResponse:
    if not ObjectId.is_valid(course_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Curso não encontrado.")

    document = await CourseRepository.from_request(request).get_by_id(ObjectId(course_id))
    if document is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Curso não encontrado.")
    return CourseDocument.model_validate(document)
