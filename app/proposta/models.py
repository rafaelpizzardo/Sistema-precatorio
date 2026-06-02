"""Models de propostas."""

import enum
from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class StatusProposta(str, enum.Enum):
    rascunho = "rascunho"
    enviada = "enviada"
    aceita = "aceita"
    recusada = "recusada"


class Proposta(Base):
    __tablename__ = "propostas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    precatorio_id: Mapped[int] = mapped_column(ForeignKey("precatorios.id"), nullable=False)
    valor_oferta: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    percentual: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    status: Mapped[StatusProposta] = mapped_column(
        Enum(StatusProposta), default=StatusProposta.rascunho
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    precatorio: Mapped["app.precatorio.models.Precatorio"] = relationship(  # type: ignore[name-defined]
        back_populates="propostas"
    )
