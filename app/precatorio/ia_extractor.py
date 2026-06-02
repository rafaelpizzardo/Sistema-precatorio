"""Extração de dados do ofício de precatório via IA (Anthropic)."""

from anthropic import AsyncAnthropic

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

_client = AsyncAnthropic(api_key=settings.anthropic_api_key)

_SYSTEM_PROMPT = """
Você é um especialista em precatórios judiciais brasileiros.
Extraia do texto do ofício de precatório as seguintes informações em JSON:
- numero_processo (string)
- tribunal (string)
- valor_nominal (número decimal em reais)
- credor (string)
- data_expedicao (string ISO 8601 ou null)
Responda APENAS com o JSON, sem explicações.
"""


async def extrair_dados_oficio(texto_oficio: str) -> dict:
    """Extrai dados estruturados de um ofício de precatório usando Claude."""
    logger.info("ia_extract_start", chars=len(texto_oficio))

    response = await _client.messages.create(
        model=settings.ai_model,
        max_tokens=settings.ai_max_tokens,
        system=_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": texto_oficio}],
    )

    import json
    result = json.loads(response.content[0].text)
    logger.info("ia_extract_done", result=result)
    return result
