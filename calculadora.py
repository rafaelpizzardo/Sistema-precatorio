"""Módulo de cálculo de atualização monetária de precatórios."""

# Taxa SELIC mensal aproximada (pode ser configurada externamente)
TAXA_SELIC_MENSAL = 0.01  # 1% ao mês


def calcular_atualizacao(valor_original: float, meses: int) -> float:
    """Calcula o valor atualizado de um precatório usando juros compostos.

    Args:
        valor_original: Valor original do precatório em reais.
        meses: Número de meses para aplicar a atualização.

    Returns:
        Valor atualizado em reais.
    """
    if valor_original < 0:
        raise ValueError("O valor original não pode ser negativo.")
    if meses < 0:
        raise ValueError("O número de meses não pode ser negativo.")

    return valor_original * (1 + TAXA_SELIC_MENSAL) ** meses
