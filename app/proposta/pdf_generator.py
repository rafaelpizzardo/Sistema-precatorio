"""Geração de PDF da proposta usando WeasyPrint."""

from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML

import app


_TEMPLATES_DIR = str(app.__file__).replace("__init__.py", "templates")


async def gerar_pdf_proposta(proposta_id: int, dados: dict) -> bytes:
    """Renderiza o template HTML e converte para PDF."""
    env = Environment(loader=FileSystemLoader(_TEMPLATES_DIR))
    template = env.get_template("proposta/proposta.html")
    html_str = template.render(**dados)
    pdf_bytes = HTML(string=html_str).write_pdf()
    return pdf_bytes
