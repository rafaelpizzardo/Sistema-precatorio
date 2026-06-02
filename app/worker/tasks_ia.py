"""Tasks Celery relacionadas à IA."""

import asyncio

from app.worker.celery_app import celery


@celery.task(name="ia.extrair_oficio", bind=True, max_retries=3)
def extrair_oficio_task(self, precatorio_id: int, texto: str) -> dict:
    """Executa extração de dados do ofício via IA em background."""
    from app.precatorio.ia_extractor import extrair_dados_oficio

    try:
        return asyncio.run(extrair_dados_oficio(texto))
    except Exception as exc:
        raise self.retry(exc=exc, countdown=30)
