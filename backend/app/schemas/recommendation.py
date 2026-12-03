"""Contrato da resposta do recomendador."""

from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.course import CourseResponse


class RecommendationItem(BaseModel):
    curso: CourseResponse
    pontuacao_relativa: float | None = Field(default=None, ge=0, le=1)
    justificativa: str


class RecommendationResponse(BaseModel):
    personalizada: bool
    items: list[RecommendationItem]
    origem: Literal["baseline", "gemini"] = "baseline"
    aviso: str | None = None
