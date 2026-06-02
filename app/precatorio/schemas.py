"""Schemas de precatório."""

from decimal import Decimal

from pydantic import BaseModel, Field


class PrecatorioCreate(BaseModel):
    numero_processo: str = Field(min_length=5)
    tribunal: str
    valor_nominal: Decimal = Field(gt=0)
    observacoes: str | None = None


class PrecatorioOut(BaseModel):
    id: int
    numero_processo: str
    tribunal: str
    valor_nominal: Decimal
    valor_atualizado: Decimal | None
    status: str

    model_config = {"from_attributes": True}
