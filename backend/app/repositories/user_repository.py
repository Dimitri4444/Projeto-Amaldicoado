"""Acesso aos usuários persistidos no MongoDB."""

from typing import Any

from bson import ObjectId
from fastapi import Request

from app.core.database import get_collection


class UserRepository:
    def __init__(self, collection: Any) -> None:
        self.collection = collection

    @classmethod
    def from_request(cls, request: Request) -> "UserRepository":
        return cls(get_collection(request, "users"))

    async def create(self, user: dict[str, Any]) -> dict[str, Any]:
        result = await self.collection.insert_one(user)
        return await self.collection.find_one({"_id": result.inserted_id})

    async def get_by_email(self, email: str) -> dict[str, Any] | None:
        return await self.collection.find_one({"email": email})

    async def get_by_id(self, user_id: ObjectId) -> dict[str, Any] | None:
        return await self.collection.find_one({"_id": user_id})

    async def update_profile(
        self, user_id: ObjectId, fields: dict[str, Any]
    ) -> dict[str, Any] | None:
        if fields:
            await self.collection.update_one({"_id": user_id}, {"$set": fields})
        return await self.get_by_id(user_id)
