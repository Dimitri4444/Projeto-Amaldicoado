"""Tipos compartilhados pelos contratos com identificadores MongoDB."""

from typing import Annotated, Any

from bson import ObjectId
from pydantic import BeforeValidator


def validate_object_id(value: Any) -> str:
    if isinstance(value, ObjectId):
        return str(value)
    if isinstance(value, str) and len(value) == 24:
        try:
            return str(ObjectId(value))
        except Exception as exc:
            raise ValueError("Identificador MongoDB inválido.") from exc
    raise ValueError("Identificador MongoDB inválido.")


MongoId = Annotated[str, BeforeValidator(validate_object_id)]
