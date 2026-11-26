"""Contratos de entrada e persistência para interações de aprendizagem."""

from datetime import datetime, timezone
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.schemas.common import MongoId


class InteractionType(str, Enum):
    VISUALIZACAO = "visualizacao"
    FAVORITO = "favorito"
    INICIO = "inicio"
    CONCLUSAO = "conclusao"


class InteractionCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    curso_id: MongoId
    tipo: InteractionType


class InteractionDocument(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    id: MongoId = Field(alias="_id")
    usuario_id: MongoId
    curso_id: MongoId
    tipo: InteractionType
    ocorrido_em: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @field_validator("ocorrido_em")
    @classmethod
    def normalizar_data_utc(cls, value: datetime) -> datetime:
        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc)


class InteractionResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: MongoId = Field(alias="_id")
    curso_id: MongoId
    tipo: InteractionType
    ocorrido_em: datetime
