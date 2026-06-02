"""Schemas de notificações."""

from datetime import datetime

from pydantic import BaseModel


class NotificacaoOut(BaseModel):
    id: int
    tipo: str
    titulo: str
    corpo: str
    lida: bool
    created_at: datetime

    model_config = {"from_attributes": True}
