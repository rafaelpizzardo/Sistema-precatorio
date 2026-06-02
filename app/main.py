"""Ponto de entrada da aplicação Kuará.

Responsabilidades:
- Criar a instância FastAPI com lifespan
- Registrar exception handlers
- Montar routers de todos os módulos
- Configurar middleware (CORS, trusted hosts)
- Expor GET /health
"""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

import structlog
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.core.exceptions import AppException
from app.core.logging import configure_logging

# Routers
from app.admin.router import router as admin_router
from app.auth.router import router as auth_router
from app.documentos.router import router as documentos_router
from app.notifications.router import router as notifications_router
from app.parceiro.router import router as parceiro_router
from app.precatorio.router import router as precatorio_router
from app.proposta.router import router as proposta_router
from app.reports.router import router as reports_router
from app.site.router import router as site_router

configure_logging()
logger = structlog.get_logger(__name__)


# ── Lifespan ────────────────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    logger.info("startup", env=settings.app_env, debug=settings.app_debug)
    # Aqui: inicializar conexões, cache warm-up, etc.
    yield
    logger.info("shutdown")
    # Aqui: fechar conexões, liberar recursos


# ── App ─────────────────────────────────────────────────────────────────────

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    docs_url="/docs" if not settings.is_production else None,
    redoc_url="/redoc" if not settings.is_production else None,
    lifespan=lifespan,
)

# ── Middleware ───────────────────────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.app_base_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Exception handlers ───────────────────────────────────────────────────────

@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    logger.warning("app_exception", detail=exc.detail, status_code=exc.status_code)
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.exception("unhandled_exception", exc_info=exc)
    return JSONResponse(status_code=500, content={"detail": "Erro interno do servidor."})


# ── Static files ─────────────────────────────────────────────────────────────

app.mount("/static", StaticFiles(directory="static"), name="static")

# ── Routers ──────────────────────────────────────────────────────────────────

API_PREFIX = "/api/v1"

app.include_router(site_router)
app.include_router(admin_router)
app.include_router(auth_router, prefix=API_PREFIX)
app.include_router(precatorio_router, prefix=API_PREFIX)
app.include_router(proposta_router, prefix=API_PREFIX)
app.include_router(documentos_router, prefix=API_PREFIX)
app.include_router(parceiro_router, prefix=API_PREFIX)
app.include_router(notifications_router, prefix=API_PREFIX)
app.include_router(reports_router, prefix=API_PREFIX)


# ── Health check ─────────────────────────────────────────────────────────────

@app.get("/health", tags=["infra"])
async def health() -> dict:
    """Verifica se a aplicação está no ar."""
    return {"status": "ok", "env": settings.app_env}
