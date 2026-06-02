"""Schemas de proposta."""

from decimal import Decimal

from pydantic import BaseModel, Field


class PropostaCreate(BaseModel):
    precatorio_id: int
    valor_oferta: Decimal = Field(gt=0)
    percentual: Decimal = Field(gt=0, le=100)


class PropostaOut(BaseModel):
    id: int
    precatorio_id: int
    valor_oferta: Decimal
    percentual: Decimal
    status: str

    model_config = {"from_attributes": True}
