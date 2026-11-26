"""Operações comuns de persistência para coleções MongoDB."""

from typing import Any

from app.core.database import get_collection
from fastapi import Request


class MongoRepository:
    def __init__(self, collection: Any) -> None:
        self.collection = collection

    @classmethod
    def from_request(cls, request: Request, collection_name: str) -> "MongoRepository":
        return cls(get_collection(request, collection_name))

    async def insert_one(self, document: dict[str, Any]) -> Any:
        result = await self.collection.insert_one(document)
        return result.inserted_id

    async def find_one(self, query: dict[str, Any]) -> dict[str, Any] | None:
        return await self.collection.find_one(query)

    async def delete_one(self, query: dict[str, Any]) -> int:
        result = await self.collection.delete_one(query)
        return result.deleted_count
