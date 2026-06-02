"""Lógica de cálculo de atualização de precatórios."""

from decimal import Decimal

# Taxa SELIC mensal referência (substituir por consulta à API do Banco Central)
TAXA_SELIC_MENSAL = Decimal("0.01")


def calcular_atualizacao(valor_nominal: Decimal, meses: int) -> Decimal:
    """Calcula o valor atualizado usando juros compostos.

    Args:
        valor_nominal: Valor original do precatório.
        meses: Número de meses de atualização.

    Returns:
        Valor atualizado.
    """
    if valor_nominal < 0:
        raise ValueError("O valor original não pode ser negativo.")
    if meses < 0:
        raise ValueError("O número de meses não pode ser negativo.")

    fator = (1 + TAXA_SELIC_MENSAL) ** meses
    return (valor_nominal * fator).quantize(Decimal("0.01"))
