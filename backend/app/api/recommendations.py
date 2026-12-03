"""Recomendações privadas e explicáveis baseadas no perfil e nas interações."""

from fastapi import APIRouter, Depends, Query, Request

from app.core.security import get_current_user
from app.repositories.course_repository import CourseRepository
from app.repositories.interaction_repository import InteractionRepository
from app.schemas.course import CourseResponse
from app.schemas.recommendation import RecommendationItem, RecommendationResponse
from app.services.recommender import recommend_courses
from app.services.ai_recommendations import recommend_with_gemini

router = APIRouter(tags=["Recomendações"])


@router.get("/recommendations", response_model=RecommendationResponse)
async def listar_recomendacoes(
    request: Request,
    limit: int = Query(default=10, ge=1, le=50),
    user: dict = Depends(get_current_user),
) -> RecommendationResponse:
    courses = await CourseRepository.from_request(request).list_for_recommendation()
    interactions = await InteractionRepository.from_request(request).recent_for_user(user["_id"])
    ranked, personalized = recommend_courses(user, courses, interactions, limit=limit)
    return RecommendationResponse(
        personalizada=personalized,
        items=[
            RecommendationItem(
                curso=CourseResponse.model_validate(item.course),
                pontuacao_relativa=item.similarity,
                justificativa=item.explanation,
            )
            for item in ranked
        ],
    )


@router.post("/recommendations/generate", response_model=RecommendationResponse)
async def gerar_recomendacoes_com_ia(
    request: Request,
    limit: int = Query(default=10, ge=1, le=20),
    user: dict = Depends(get_current_user),
) -> RecommendationResponse:
    courses = await CourseRepository.from_request(request).list_for_recommendation()
    interactions = await InteractionRepository.from_request(request).recent_for_user(user["_id"])
    return await recommend_with_gemini(user, courses, interactions, limit=limit)
