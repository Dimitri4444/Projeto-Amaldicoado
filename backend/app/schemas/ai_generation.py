"""Contratos estruturados para conteúdo gerado pelo Gemini."""

from pydantic import BaseModel, ConfigDict, Field


class GeminiRecommendation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    course_id: str = Field(pattern=r"^[0-9a-fA-F]{24}$")
    reason: str = Field(min_length=5, max_length=400)


class GeminiRecommendationOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    recommendations: list[GeminiRecommendation] = Field(min_length=1, max_length=20)


class GeminiPathStep(BaseModel):
    model_config = ConfigDict(extra="forbid")

    course_id: str = Field(pattern=r"^[0-9a-fA-F]{24}$")
    objective: str = Field(min_length=3, max_length=300)
    reason: str = Field(min_length=5, max_length=400)


class GeminiLearningPathOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=3, max_length=120)
    description: str = Field(min_length=10, max_length=600)
    steps: list[GeminiPathStep] = Field(min_length=1, max_length=8)
