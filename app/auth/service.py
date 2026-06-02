"""Lógica de negócio de autenticação."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.models import User
from app.auth.schemas import LoginRequest, RegisterRequest
from app.core.exceptions import ConflictError, UnauthorizedError
from app.core.security import create_access_token, create_refresh_token, hash_password, verify_password


async def register_user(db: AsyncSession, data: RegisterRequest) -> User:
    existing = await db.scalar(select(User).where(User.email == data.email))
    if existing:
        raise ConflictError("E-mail já cadastrado.")

    user = User(
        email=data.email,
        hashed_password=hash_password(data.password),
        full_name=data.full_name,
    )
    db.add(user)
    await db.flush()
    return user


async def authenticate(db: AsyncSession, data: LoginRequest) -> tuple[str, str]:
    user = await db.scalar(select(User).where(User.email == data.email))
    if not user or not verify_password(data.password, user.hashed_password):
        raise UnauthorizedError("E-mail ou senha inválidos.")
    if not user.is_active:
        raise UnauthorizedError("Conta desativada.")

    access = create_access_token(user.id, extra={"role": user.role})
    refresh = create_refresh_token(user.id)
    return access, refresh
