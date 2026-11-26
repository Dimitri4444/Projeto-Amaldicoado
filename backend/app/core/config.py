"""Configuração carregada do ambiente e, quando disponível, do arquivo .env."""

import os

from dotenv import load_dotenv

load_dotenv()


def _read_origins() -> list[str]:
    value = os.getenv("CORS_ORIGINS", "http://localhost:3000")
    return [origin.strip() for origin in value.split(",") if origin.strip()]


CORS_ORIGINS = _read_origins()
