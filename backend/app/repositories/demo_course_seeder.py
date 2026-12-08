"""Insert missing demo courses without overwriting existing data."""

from typing import Any

from app.data.demo_courses import DEMO_COURSES
from app.schemas.course import CourseCreate


async def ensure_demo_courses(database: Any) -> None:
    collection = database["courses"]
    for demo in DEMO_COURSES:
        course_data = {key: value for key, value in demo.items() if key != "_id"}
        course = CourseCreate.model_validate(course_data).model_dump(mode="json")
        await collection.update_one(
            {"_id": demo["_id"]},
            {"$setOnInsert": course},
            upsert=True,
        )
        # Add missing base resources and curated articles without replacing user edits.
        await collection.update_one(
            {"_id": demo["_id"], "recursos": {"$exists": False}},
            {"$set": {"recursos": course["recursos"]}},
        )
        articles = [resource for resource in course["recursos"] if resource["tipo"] == "artigo"]
        if articles:
            await collection.update_one(
                {"_id": demo["_id"]},
                {"$addToSet": {"recursos": {"$each": articles}}},
            )
