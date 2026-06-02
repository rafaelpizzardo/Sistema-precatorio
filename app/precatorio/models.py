"""Models de precatórios."""

import enum
from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class StatusPrecatorio(str, enum.Enum):
    rascunho = "rascunho"
    analise = "analise"
    aprovado = "aprovado"
    reprovado = "reprovado"
    contratado = "contratado"


class Precatorio(Base):
    __tablename__ = "precatorios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    numero_processo: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    tribunal: Mapped[str] = mapped_column(String(100), nullable=False)
    valor_nominal: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    valor_atualizado: Mapped[Decimal | None] = mapped_column(Numeric(15, 2))
    observacoes: Mapped[str | None] = mapped_column(Text)
    status: Mapped[StatusPrecatorio] = mapped_column(
        Enum(StatusPrecatorio), default=StatusPrecatorio.rascunho, nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    propostas: Mapped[list["app.proposta.models.Proposta"]] = relationship(  # type: ignore[name-defined]
        back_populates="precatorio"
    )
