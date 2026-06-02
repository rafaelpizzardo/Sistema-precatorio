"""Schemas de parceiro."""

from pydantic import BaseModel


class ParceiroOut(BaseModel):
    id: int
    razao_social: str
    cnpj: str

    model_config = {"from_attributes": True}
