"""Instância do Celery."""

from celery import Celery

from app.core.config import settings

celery = Celery(
    "kuara",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=[
        "app.worker.tasks_ia",
        "app.worker.tasks_email",
        "app.worker.tasks_reports",
    ],
)

celery.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="America/Sao_Paulo",
    enable_utc=True,
    task_track_started=True,
)
