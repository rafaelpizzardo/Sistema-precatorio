"""Tasks Celery de envio de e-mail."""

from app.worker.celery_app import celery


@celery.task(name="email.send", bind=True, max_retries=3)
def send_email_task(self, to: str, subject: str, template: str, context: dict) -> None:
    """Envia e-mail em background."""
    import asyncio
    import aiosmtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from jinja2 import Environment, FileSystemLoader

    from app.core.config import settings

    env = Environment(loader=FileSystemLoader("app/templates/emails"))
    html = env.get_template(template).render(**context)

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = settings.smtp_from
    msg["To"] = to
    msg.attach(MIMEText(html, "html"))

    async def _send():
        await aiosmtplib.send(
            msg,
            hostname=settings.smtp_host,
            port=settings.smtp_port,
            username=settings.smtp_user,
            password=settings.smtp_password,
            use_tls=settings.smtp_use_tls,
        )

    try:
        asyncio.run(_send())
    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)
