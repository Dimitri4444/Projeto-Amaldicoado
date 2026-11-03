from pydantic import BaseModel, Field
from typing import List, Optional


# Informações do estudante
class Estudante(BaseModel):

    nome: str = Field(
        min_length=2,
        description="Nome do estudante"
    )

    email: str

    nivel_conhecimento: str

    interesses: List[str]

    tecnologias_interesse: List[str]

    objetivo_profissional: str

    disponibilidade_diaria: int = Field(
        gt=0,
        description="Tempo disponível em minutos por dia"
    )

    conhecimentos_previos: Optional[List[str]] = []


# Perfil estruturado gerado pela IA
class PerfilAprendizagem(BaseModel):

    nivel: str

    areas_interesse: List[str]

    tecnologias_recomendadas: List[str]

    objetivo: str

    horas_semanais: float

    recomendacoes: List[str]
