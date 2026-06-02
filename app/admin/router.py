"""Rotas do painel administrativo interno."""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.auth.dependencies import require_role
from app.auth.models import UserRole

router = APIRouter(prefix="/admin", tags=["admin"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse, dependencies=[Depends(require_role(UserRole.admin))])
async def dashboard(request: Request):
    return templates.TemplateResponse("admin/dashboard.html", {"request": request})
