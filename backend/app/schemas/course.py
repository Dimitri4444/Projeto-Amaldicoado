"""Contratos do catálogo de cursos."""

from typing import Literal

from pydantic import AnyHttpUrl, BaseModel, ConfigDict, Field

from app.schemas.common import MongoId

CourseLevel = Literal["iniciante", "intermediario", "avancado"]
LearningResourceType = Literal["curso", "video", "documentacao", "artigo"]


class LearningResource(BaseModel):
    titulo: str = Field(min_length=3, max_length=160)
    tipo: LearningResourceType
    url: AnyHttpUrl


class CourseFields(BaseModel):
    titulo: str = Field(min_length=3, max_length=160)
    descricao: str = Field(min_length=10, max_length=5000)
    categoria: str = Field(min_length=2, max_length=80)
    nivel: CourseLevel
    tags: list[str] = Field(min_length=1, max_length=30)
    carga_horaria_horas: float = Field(gt=0, le=1000)
    idioma: str = Field(default="pt-BR", min_length=2, max_length=20)
    url: AnyHttpUrl | None = None
    recursos: list[LearningResource] = Field(default_factory=list, max_length=10)
    demonstracao: bool = True


class CourseCreate(CourseFields):
    model_config = ConfigDict(extra="forbid")


class CourseDocument(CourseFields):
    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    id: MongoId = Field(alias="_id")


class CourseResponse(CourseDocument):
    pass


class CourseListResponse(BaseModel):
    items: list[CourseResponse]
    total: int = Field(ge=0)
    limit: int = Field(ge=1, le=100)
    offset: int = Field(ge=0)
