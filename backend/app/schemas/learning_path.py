"""Contratos para geração, persistência e consulta de trilhas."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import MongoId
from app.schemas.course import CourseResponse


class LearningPathRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    objetivo: str = Field(min_length=3, max_length=500)
    limite_cursos: int = Field(default=4, ge=1, le=8)


class LearningPathStep(BaseModel):
    ordem: int = Field(ge=1, le=8)
    curso: CourseResponse
    objetivo: str = Field(min_length=3, max_length=300)
    justificativa: str = Field(min_length=5, max_length=400)


class LearningPathResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: MongoId = Field(alias="_id")
    titulo: str = Field(min_length=3, max_length=120)
    descricao: str = Field(min_length=10, max_length=600)
    objetivo: str = Field(min_length=3, max_length=500)
    etapas: list[LearningPathStep] = Field(min_length=1, max_length=8)
    origem: Literal["baseline", "gemini"]
    modelo: str | None = None
    criado_em: datetime


class LearningPathListResponse(BaseModel):
    items: list[LearningPathResponse]
    total: int = Field(ge=0)
    limit: int = Field(ge=1, le=100)
    offset: int = Field(ge=0)
