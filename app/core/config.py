"""Configurações centrais via pydantic-settings."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ── Application ─────────────────────────────────────────
    app_name: str = "Kuara"
    app_env: Literal["development", "staging", "production"] = "development"
    app_secret_key: str = Field(min_length=32)
    app_debug: bool = True
    app_base_url: str = "http://localhost:8000"

    # ── Database ────────────────────────────────────────────
    db_host: str = "localhost"
    db_port: int = 3306
    db_name: str = "kuara"
    db_user: str = "kuara_app"
    db_password: str = Field(min_length=8)
    db_pool_size: int = 20
    db_max_overflow: int = 10

    # ── Redis ───────────────────────────────────────────────
    redis_url: str = "redis://localhost:6379/0"
    redis_session_db: int = 1
    redis_cache_db: int = 2

    # ── Auth ────────────────────────────────────────────────
    jwt_access_secret: str = Field(min_length=32)
    jwt_refresh_secret: str = Field(min_length=32)
    jwt_access_expire_minutes: int = 30
    jwt_refresh_expire_days: int = 7

    # ── Storage ─────────────────────────────────────────────
    storage_backend: Literal["local", "minio"] = "local"
    storage_local_path: str = "/data/uploads"
    minio_endpoint: str = ""
    minio_access_key: str = ""
    minio_secret_key: str = ""
    minio_bucket: str = "kuara-docs"

    # ── Email ───────────────────────────────────────────────
    smtp_host: str = "smtp.example.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = "noreply@kuara.com.br"
    smtp_use_tls: bool = True

    # ── IA / Anthropic ──────────────────────────────────────
    anthropic_api_key: str = ""
    ai_model: str = "claude-sonnet-4-6"
    ai_max_tokens: int = 2048

    # ── Celery ──────────────────────────────────────────────
    celery_broker_url: str = "redis://localhost:6379/0"
    celery_result_backend: str = "redis://localhost:6379/0"

    # ── Computed ────────────────────────────────────────────
    @property
    def db_url(self) -> str:
        """URL assíncrona para SQLAlchemy (aiomysql)."""
        return (
            f"mysql+aiomysql://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
            "?charset=utf8mb4"
        )

    @property
    def db_url_sync(self) -> str:
        """URL síncrona para Alembic (pymysql)."""
        return (
            f"mysql+pymysql://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
            "?charset=utf8mb4"
        )

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]


settings: Settings = get_settings()
