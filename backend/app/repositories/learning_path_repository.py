"""Persistência das trilhas pertencentes a cada usuário."""

from typing import Any

from bson import ObjectId
from fastapi import Request

from app.core.database import get_collection


class LearningPathRepository:
    def __init__(self, collection: Any) -> None:
        self.collection = collection

    @classmethod
    def from_request(cls, request: Request) -> "LearningPathRepository":
        return cls(get_collection(request, "learning_paths"))

    async def create(self, document: dict[str, Any]) -> dict[str, Any]:
        result = await self.collection.insert_one(document)
        return await self.collection.find_one({"_id": result.inserted_id})

    async def list_for_user(
        self, user_id: ObjectId, *, limit: int, offset: int
    ) -> tuple[list[dict[str, Any]], int]:
        query = {"usuario_id": user_id}
        total = await self.collection.count_documents(query)
        cursor = (
            self.collection.find(query)
            .sort([("criado_em", -1), ("_id", -1)])
            .skip(offset)
            .limit(limit)
        )
        return await cursor.to_list(length=limit), total

    async def get_for_user(
        self, path_id: ObjectId, user_id: ObjectId
    ) -> dict[str, Any] | None:
        return await self.collection.find_one({"_id": path_id, "usuario_id": user_id})
