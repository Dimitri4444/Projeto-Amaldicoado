"""Geração de trilhas com cursos limitados ao catálogo persistido."""

import logging
from datetime import datetime, timezone
from typing import Any

from app.core.config import GEMINI_API_KEY, GEMINI_MODEL
from app.services.gemini_client import (
    GeminiGenerationError,
    draft_learning_path_with_gemini,
)
from app.services.recommender import RankedCourse, recommend_courses

logger = logging.getLogger(__name__)


def _course_id(course: dict[str, Any]) -> str:
    return str(course.get("_id", course.get("id", "")))


def _to_step(course: dict[str, Any], order: int, objective: str, reason: str) -> dict[str, Any]:
    from app.schemas.course import CourseResponse

    return {
        "ordem": order,
        "curso": CourseResponse.model_validate(course).model_dump(mode="json", by_alias=True),
        "objetivo": objective,
        "justificativa": reason,
    }


def _baseline_draft(
    objective: str, ranked: list[RankedCourse], limit: int
) -> tuple[str, str, list[dict[str, Any]]]:
    selected = ranked[:limit]
    steps = [
        _to_step(
            item.course,
            order,
            f"Desenvolver conhecimentos em {item.course.get('categoria', 'este tema')}.",
            "Selecionado pelo ranking local de conteúdo e metadados do curso.",
        )
        for order, item in enumerate(selected, start=1)
    ]
    return (
        f"Trilha: {objective}"[:120],
        "Sequência inicial organizada pelo recomendador local com os cursos disponíveis no catálogo.",
        steps,
    )


async def generate_learning_path(
    *,
    objective: str,
    profile: dict[str, Any],
    courses: list[dict[str, Any]],
    interactions: list[dict[str, Any]],
    limit: int,
) -> dict[str, Any]:
    goals = list(profile.get("objetivos_aprendizagem") or [])
    if objective not in goals:
        goals.append(objective)
    learning_profile = {**profile, "objetivos_aprendizagem": goals}
    candidate_limit = min(max(limit * 3, 12), 30, len(courses))
    ranked, _ = recommend_courses(
        learning_profile, courses, interactions, limit=candidate_limit
    )
    if not ranked:
        raise ValueError("Não há cursos disponíveis para gerar uma trilha.")

    candidate_courses = [item.course for item in ranked]
    course_by_id = {_course_id(course): course for course in candidate_courses}
    origin = "baseline"
    title, description, steps = _baseline_draft(objective, ranked, limit)

    if GEMINI_API_KEY:
        try:
            generated = await draft_learning_path_with_gemini(
                objective=objective,
                interests=list(profile.get("interesses") or []),
                goals=goals,
                courses=candidate_courses,
                limit=limit,
            )
            ids = [step.course_id.lower() for step in generated.steps]
            if (
                len(ids) > limit
                or len(ids) != len(set(ids))
                or any(course_id not in course_by_id for course_id in ids)
            ):
                raise GeminiGenerationError("O Gemini retornou cursos fora da seleção.")
            title = generated.title
            description = generated.description
            steps = [
                _to_step(
                    course_by_id[step.course_id.lower()],
                    order,
                    step.objective,
                    step.reason,
                )
                for order, step in enumerate(generated.steps, start=1)
            ]
            origin = "gemini"
        except Exception as exc:
            logger.warning("Geração Gemini indisponível; usando baseline (%s).", type(exc).__name__)

    return {
        "titulo": title,
        "descricao": description,
        "objetivo": objective,
        "etapas": steps,
        "origem": origin,
        "modelo": GEMINI_MODEL if origin == "gemini" else None,
        "criado_em": datetime.now(timezone.utc),
    }
