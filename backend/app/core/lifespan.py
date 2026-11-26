"""Gerencia a conexão MongoDB durante o ciclo de vida da API."""

from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from pymongo.errors import PyMongoError

from app.core.config import MONGODB_DATABASE
from app.core.database import create_mongo_client

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = create_mongo_client()
    try:
        await client.admin.command("ping")
    except PyMongoError:
        await client.close()
        logger.error("Não foi possível estabelecer conexão com o MongoDB.")
        raise RuntimeError("Banco de dados indisponível; verifique a configuração.") from None

    app.state.mongo_client = client
    app.state.database = client[MONGODB_DATABASE]
    try:
        yield
    finally:
        await client.close()
