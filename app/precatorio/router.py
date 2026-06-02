"""Rotas de precatórios."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.dependencies import get_current_user
from app.auth.models import User
from app.core.database import get_db
from app.precatorio import service
from app.precatorio.schemas import PrecatorioCreate, PrecatorioOut

router = APIRouter(prefix="/precatorios", tags=["precatorios"])


@router.post("/", response_model=PrecatorioOut, status_code=201)
async def criar(
    data: PrecatorioCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return await service.criar_precatorio(db, data, user)


@router.get("/", response_model=list[PrecatorioOut])
async def listar(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return await service.listar_precatorios(db, user)
