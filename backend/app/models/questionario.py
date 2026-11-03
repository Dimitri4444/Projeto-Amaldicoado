from pydantic import BaseModel, Field
from typing import List


class RespostasQuestionario(BaseModel):

    nivel_conhecimento: str

    areas_interesse: List[str] = Field(
        min_length=1
    )

    tecnologias_interesse: List[str] = Field(
        min_length=1
    )

    objetivo_profissional: str = Field(
        min_length=3
    )

    disponibilidade_diaria: int = Field(
        gt=0,
        le=1440
    )

    conhecimentos_previos: List[str] = []
    
    dificuldades: List[str] = []

    estilo_aprendizagem: str
