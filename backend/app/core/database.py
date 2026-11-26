"""Acesso à conexão e ao banco MongoDB da aplicação."""

from typing import Any

from fastapi import Request
from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase

from app.core.config import MONGODB_DATABASE, MONGODB_URL


def create_mongo_client() -> AsyncMongoClient:
    return AsyncMongoClient(
        MONGODB_URL,
        serverSelectionTimeoutMS=5000,
    )


def get_database(request: Request) -> AsyncDatabase:
    return request.app.state.database


def get_collection(request: Request, name: str) -> Any:
    return get_database(request)[name]
