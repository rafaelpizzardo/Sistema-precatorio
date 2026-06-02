"""Schemas de documentos."""

from pydantic import BaseModel


class DocumentoOut(BaseModel):
    id: int
    nome_arquivo: str
    mime_type: str
    tamanho_bytes: int

    model_config = {"from_attributes": True}
