"""Insere cursos de demonstração ausentes, sem sobrescrever dados existentes."""

from typing import Any

from app.data.demo_courses import DEMO_COURSES
from app.schemas.course import CourseCreate


async def ensure_demo_courses(database: Any) -> None:
    collection = database["courses"]
    for demo in DEMO_COURSES:
        course = CourseCreate.model_validate(demo).model_dump(mode="json")
        await collection.update_one(
            {"_id": demo["_id"]},
            {"$setOnInsert": course},
            upsert=True,
        )
