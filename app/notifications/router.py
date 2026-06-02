"""Rotas de notificações."""

from fastapi import APIRouter

router = APIRouter(prefix="/notificacoes", tags=["notificacoes"])

# TODO: implementar listagem e marcação de lidas
