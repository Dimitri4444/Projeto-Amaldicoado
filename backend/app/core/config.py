"""Configuração carregada do ambiente e, quando disponível, do arquivo .env."""

import os

from dotenv import load_dotenv

load_dotenv()


def _read_origins() -> list[str]:
    value = os.getenv("CORS_ORIGINS", "http://localhost:3000")
    return [origin.strip() for origin in value.split(",") if origin.strip()]


CORS_ORIGINS = _read_origins()
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE", "trilhas_inteligentes")
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))


def validate_auth_config() -> None:
    if len(JWT_SECRET_KEY.encode("utf-8")) < 32:
        raise RuntimeError("JWT_SECRET_KEY deve conter ao menos 32 bytes aleatórios.")
    if ACCESS_TOKEN_EXPIRE_MINUTES < 1:
        raise RuntimeError("ACCESS_TOKEN_EXPIRE_MINUTES deve ser maior que zero.")
