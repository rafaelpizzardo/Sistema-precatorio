"""Tasks Celery de geração de relatórios."""

from app.worker.celery_app import celery


@celery.task(name="reports.generate")
def generate_report_task(report_type: str, params: dict) -> str:
    """Gera relatório em background e retorna storage_key do PDF."""
    # TODO: implementar geração de relatórios
    raise NotImplementedError(f"Relatório '{report_type}' ainda não implementado.")
