"""Contratos de entrada, persistência e resposta para usuários."""

from datetime import datetime, timezone

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

from app.schemas.common import MongoId


class UserCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nome: str = Field(min_length=2, max_length=100)
    email: EmailStr
    senha: str = Field(min_length=8, max_length=128, repr=False)
    interesses: list[str] = Field(default_factory=list, max_length=30)
    objetivos_aprendizagem: list[str] = Field(default_factory=list, max_length=20)

    @field_validator("nome")
    @classmethod
    def nome_sem_espacos_externos(cls, value: str) -> str:
        normalized = value.strip()
        if len(normalized) < 2:
            raise ValueError("O nome deve conter ao menos 2 caracteres.")
        return normalized


class UserLogin(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    senha: str = Field(min_length=1, max_length=128, repr=False)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserDocument(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    id: MongoId = Field(alias="_id")
    nome: str = Field(min_length=2, max_length=100)
    email: EmailStr
    senha_hash: str = Field(min_length=1, repr=False)
    interesses: list[str] = Field(default_factory=list, max_length=30)
    objetivos_aprendizagem: list[str] = Field(default_factory=list, max_length=20)
    criado_em: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class UserResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: MongoId = Field(alias="_id")
    nome: str
    email: EmailStr
    interesses: list[str] = Field(default_factory=list)
    objetivos_aprendizagem: list[str] = Field(default_factory=list)
    criado_em: datetime | None = None


class UserProfileUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    interesses: list[str] | None = Field(default=None, max_length=30)
    objetivos_aprendizagem: list[str] | None = Field(default=None, max_length=20)

    @field_validator("interesses", "objetivos_aprendizagem", mode="before")
    @classmethod
    def rejeitar_nulos(cls, value: object) -> object:
        if value is None:
            raise ValueError("Envie uma lista; use uma lista vazia para limpar o campo.")
        return value
