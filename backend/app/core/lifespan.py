"""Gerencia conexão MongoDB e dados demonstrativos durante o ciclo de vida da API."""

from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from pymongo.errors import PyMongoError

from app.core.config import MONGODB_DATABASE, validate_auth_config
from app.core.database import create_mongo_client
from app.repositories.demo_course_seeder import ensure_demo_courses

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    validate_auth_config()
    client = create_mongo_client()
    try:
        await client.admin.command("ping")
        database = client[MONGODB_DATABASE]
        await database["users"].create_index("email", unique=True)
        await database["learning_paths"].create_index(
            [("usuario_id", 1), ("criado_em", -1)]
        )
        await ensure_demo_courses(database)
    except PyMongoError:
        await client.close()
        logger.error("Não foi possível inicializar a persistência MongoDB.")
        raise RuntimeError("Banco de dados indisponível; verifique a configuração.") from None

    app.state.mongo_client = client
    app.state.database = database
    try:
        yield
    finally:
        await client.close()
