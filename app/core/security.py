"""JWT, bcrypt e helpers de token."""

from datetime import UTC, datetime, timedelta
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=12)


# ── Senhas ──────────────────────────────────────────────────────────────────

def hash_password(plain: str) -> str:
    return pwd_context.hash(plain)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


# ── JWT ─────────────────────────────────────────────────────────────────────

def _create_token(data: dict[str, Any], secret: str, expires_delta: timedelta) -> str:
    payload = data.copy()
    payload["exp"] = datetime.now(UTC) + expires_delta
    payload["iat"] = datetime.now(UTC)
    return jwt.encode(payload, secret, algorithm="HS256")


def create_access_token(subject: str | int, extra: dict[str, Any] | None = None) -> str:
    data: dict[str, Any] = {"sub": str(subject), **(extra or {})}
    return _create_token(
        data,
        settings.jwt_access_secret,
        timedelta(minutes=settings.jwt_access_expire_minutes),
    )


def create_refresh_token(subject: str | int) -> str:
    return _create_token(
        {"sub": str(subject), "type": "refresh"},
        settings.jwt_refresh_secret,
        timedelta(days=settings.jwt_refresh_expire_days),
    )


def decode_access_token(token: str) -> dict[str, Any]:
    try:
        return jwt.decode(token, settings.jwt_access_secret, algorithms=["HS256"])
    except JWTError as exc:
        raise ValueError("Token de acesso inválido ou expirado.") from exc


def decode_refresh_token(token: str) -> dict[str, Any]:
    try:
        payload = jwt.decode(token, settings.jwt_refresh_secret, algorithms=["HS256"])
        if payload.get("type") != "refresh":
            raise ValueError("Tipo de token incorreto.")
        return payload
    except JWTError as exc:
        raise ValueError("Refresh token inválido ou expirado.") from exc
