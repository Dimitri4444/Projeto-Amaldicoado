"""Consultas do histórico de interações do usuário."""

from typing import Any

from bson import ObjectId
from fastapi import Request

from app.core.database import get_collection


class InteractionRepository:
    def __init__(self, collection: Any) -> None:
        self.collection = collection

    @classmethod
    def from_request(cls, request: Request) -> "InteractionRepository":
        return cls(get_collection(request, "interactions"))

    async def list_for_user(
        self, user_id: ObjectId, *, limit: int, offset: int
    ) -> tuple[list[dict[str, Any]], int]:
        query = {"usuario_id": user_id}
        total = await self.collection.count_documents(query)
        pipeline = [
            {"$match": query},
            {"$sort": {"ocorrido_em": -1, "_id": -1}},
            {"$skip": offset},
            {"$limit": limit},
            {
                "$lookup": {
                    "from": "courses",
                    "localField": "curso_id",
                    "foreignField": "_id",
                    "as": "curso",
                }
            },
            {"$unwind": {"path": "$curso", "preserveNullAndEmptyArrays": True}},
            {
                "$project": {
                    "_id": 1,
                    "curso_id": 1,
                    "tipo": 1,
                    "ocorrido_em": 1,
                    "curso_titulo": {"$ifNull": ["$curso.titulo", None]},
                    "curso_categoria": {"$ifNull": ["$curso.categoria", None]},
                }
            },
        ]
        cursor = await self.collection.aggregate(pipeline)
        items = await cursor.to_list(length=limit)
        return items, total

    async def recent_for_user(self, user_id: ObjectId, *, limit: int = 100) -> list[dict[str, Any]]:
        cursor = self.collection.find({"usuario_id": user_id}).sort(
            [("ocorrido_em", -1), ("_id", -1)]
        ).limit(limit)
        return await cursor.to_list(length=limit)
