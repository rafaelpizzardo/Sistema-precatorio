"""Serviço de precatórios."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.models import User
from app.core.exceptions import ForbiddenError, NotFoundError
from app.precatorio.calculator import calcular_atualizacao
from app.precatorio.models import Precatorio
from app.precatorio.schemas import PrecatorioCreate


async def criar_precatorio(db: AsyncSession, data: PrecatorioCreate, user: User) -> Precatorio:
    prec = Precatorio(user_id=user.id, **data.model_dump())
    db.add(prec)
    await db.flush()
    return prec


async def listar_precatorios(db: AsyncSession, user: User) -> list[Precatorio]:
    result = await db.scalars(select(Precatorio).where(Precatorio.user_id == user.id))
    return list(result.all())


async def atualizar_valor(db: AsyncSession, precatorio_id: int, meses: int, user: User) -> Precatorio:
    prec = await db.get(Precatorio, precatorio_id)
    if not prec:
        raise NotFoundError("Precatório não encontrado.")
    if prec.user_id != user.id:
        raise ForbiddenError()

    prec.valor_atualizado = calcular_atualizacao(prec.valor_nominal, meses)
    await db.flush()
    return prec
