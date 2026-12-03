"""Orquestra o ranking local e o refinamento opcional pelo Gemini."""

import logging
from typing import Any

from app.schemas.recommendation import RecommendationItem, RecommendationResponse
from app.services.gemini_client import GeminiGenerationError, rank_courses_with_gemini
from app.services.recommender import RankedCourse, recommend_courses

logger = logging.getLogger(__name__)


def _course_id(course: dict[str, Any]) -> str:
    return str(course.get("_id", course.get("id", "")))


def _items(ranked: list[RankedCourse]) -> list[RecommendationItem]:
    from app.schemas.course import CourseResponse

    return [
        RecommendationItem(
            curso=CourseResponse.model_validate(item.course),
            pontuacao_relativa=item.similarity,
            justificativa=item.explanation,
        )
        for item in ranked
    ]


async def recommend_with_gemini(
    profile: dict[str, Any],
    courses: list[dict[str, Any]],
    interactions: list[dict[str, Any]],
    *,
    limit: int,
) -> RecommendationResponse:
    baseline, personalized = recommend_courses(profile, courses, interactions, limit=limit)
    fallback = RecommendationResponse(
        personalizada=personalized,
        items=_items(baseline),
        origem="baseline",
    )
    if not baseline:
        return fallback

    candidate_limit = min(max(limit * 3, 12), 30, len(courses))
    candidates, _ = recommend_courses(
        profile, courses, interactions, limit=candidate_limit
    )
    candidate_courses = [item.course for item in candidates]
    candidate_by_id = {_course_id(course): course for course in candidate_courses}
    score_by_id = {_course_id(item.course): item.similarity for item in candidates}

    try:
        generated = await rank_courses_with_gemini(
            interests=profile.get("interesses") or [],
            goals=profile.get("objetivos_aprendizagem") or [],
            courses=candidate_courses,
            limit=limit,
        )
        ids = [item.course_id.lower() for item in generated.recommendations]
        if len(ids) != len(set(ids)) or any(course_id not in candidate_by_id for course_id in ids):
            raise GeminiGenerationError("O Gemini retornou cursos fora da seleção.")

        from app.schemas.course import CourseResponse

        return RecommendationResponse(
            personalizada=personalized,
            origem="gemini",
            items=[
                RecommendationItem(
                    curso=CourseResponse.model_validate(candidate_by_id[item.course_id.lower()]),
                    pontuacao_relativa=score_by_id[item.course_id.lower()],
                    justificativa=item.reason,
                )
                for item in generated.recommendations[:limit]
            ],
        )
    except Exception as exc:
        logger.warning("Recomendação Gemini indisponível; usando baseline (%s).", type(exc).__name__)
        fallback.aviso = "Não foi possível usar o Gemini agora; exibimos o ranking local."
        return fallback
