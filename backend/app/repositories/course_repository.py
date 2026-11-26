"""Acesso paginado e filtrado ao catálogo MongoDB."""

from typing import Any

from bson import ObjectId

from app.core.database import get_collection
from fastapi import Request


class CourseRepository:
    def __init__(self, collection: Any) -> None:
        self.collection = collection

    @classmethod
    def from_request(cls, request: Request) -> "CourseRepository":
        return cls(get_collection(request, "courses"))

    async def list_courses(
        self,
        *,
        limit: int,
        offset: int,
        category: str | None = None,
        level: str | None = None,
        tags: list[str] | None = None,
    ) -> tuple[list[dict[str, Any]], int]:
        query: dict[str, Any] = {}
        if category:
            query["categoria"] = {"$regex": f"^{category}$", "$options": "i"}
        if level:
            query["nivel"] = level
        if tags:
            query["tags"] = {"$all": tags}

        total = await self.collection.count_documents(query)
        cursor = self.collection.find(query).sort("titulo", 1).skip(offset).limit(limit)
        return await cursor.to_list(length=limit), total

    async def get_by_id(self, course_id: ObjectId) -> dict[str, Any] | None:
        return await self.collection.find_one({"_id": course_id})

    async def list_for_recommendation(self, *, limit: int = 500) -> list[dict[str, Any]]:
        cursor = self.collection.find({}).sort("titulo", 1).limit(limit)
        return await cursor.to_list(length=limit)