"""Testes determinísticos para validação e fallback da geração de IA."""

import sys
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.data.demo_courses import DEMO_COURSES
from app.schemas.ai_generation import (
    GeminiLearningPathOutput,
    GeminiPathStep,
    GeminiRecommendation,
    GeminiRecommendationOutput,
)
from app.services.ai_recommendations import recommend_with_gemini
from app.services.learning_path_service import generate_learning_path


class AIRecommendationTests(unittest.IsolatedAsyncioTestCase):
    async def test_uses_only_catalog_courses_in_gemini_order(self) -> None:
        courses = list(DEMO_COURSES[:3])
        generated = GeminiRecommendationOutput(
            recommendations=[
                GeminiRecommendation(
                    course_id=str(courses[1]["_id"]),
                    reason="O curso aborda análise de dados com Python.",
                )
            ]
        )
        with patch(
            "app.services.ai_recommendations.rank_courses_with_gemini",
            new=AsyncMock(return_value=generated),
        ):
            result = await recommend_with_gemini(
                {"interesses": ["dados"], "objetivos_aprendizagem": ["analisar dados"]},
                courses,
                [],
                limit=5,
            )

        self.assertEqual(result.origem, "gemini")
        self.assertEqual(result.items[0].curso.id, str(courses[1]["_id"]))

    async def test_unknown_gemini_course_falls_back_to_local_ranking(self) -> None:
        generated = GeminiRecommendationOutput(
            recommendations=[
                GeminiRecommendation(
                    course_id="ffffffffffffffffffffffff",
                    reason="Curso que não existe no catálogo.",
                )
            ]
        )
        with patch(
            "app.services.ai_recommendations.rank_courses_with_gemini",
            new=AsyncMock(return_value=generated),
        ):
            result = await recommend_with_gemini(
                {"interesses": [], "objetivos_aprendizagem": []},
                list(DEMO_COURSES[:2]),
                [],
                limit=2,
            )

        self.assertEqual(result.origem, "baseline")
        self.assertIsNotNone(result.aviso)
        self.assertEqual(len(result.items), 2)


class LearningPathTests(unittest.IsolatedAsyncioTestCase):
    async def test_missing_key_uses_catalog_baseline(self) -> None:
        with patch("app.services.learning_path_service.GEMINI_API_KEY", ""):
            result = await generate_learning_path(
                objective="Aprender Python",
                profile={"interesses": ["programação"], "objetivos_aprendizagem": []},
                courses=list(DEMO_COURSES[:3]),
                interactions=[],
                limit=2,
            )

        self.assertEqual(result["origem"], "baseline")
        self.assertEqual(len(result["etapas"]), 2)
        self.assertIsNone(result["modelo"])

    async def test_unknown_course_in_gemini_path_uses_baseline(self) -> None:
        generated = GeminiLearningPathOutput(
            title="Trilha de dados",
            description="Uma sequência curta para iniciar em análise de dados.",
            steps=[
                GeminiPathStep(
                    course_id="ffffffffffffffffffffffff",
                    objective="Praticar conceitos de dados.",
                    reason="Este curso faria parte da sequência.",
                )
            ],
        )
        with (
            patch("app.services.learning_path_service.GEMINI_API_KEY", "configured"),
            patch(
                "app.services.learning_path_service.draft_learning_path_with_gemini",
                new=AsyncMock(return_value=generated),
            ),
        ):
            result = await generate_learning_path(
                objective="Aprender Python",
                profile={"interesses": ["programação"], "objetivos_aprendizagem": []},
                courses=list(DEMO_COURSES[:3]),
                interactions=[],
                limit=2,
            )

        self.assertEqual(result["origem"], "baseline")
        self.assertEqual(len(result["etapas"]), 2)


if __name__ == "__main__":
    unittest.main()
