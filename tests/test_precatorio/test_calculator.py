"""Testes da calculadora de precatórios."""

from decimal import Decimal

import pytest

from app.precatorio.calculator import calcular_atualizacao


def test_valor_zero_meses_zero():
    assert calcular_atualizacao(Decimal("1000.00"), 0) == Decimal("1000.00")


def test_valor_atualizado_positivo():
    resultado = calcular_atualizacao(Decimal("1000.00"), 12)
    assert resultado > Decimal("1000.00")


def test_valor_negativo_levanta_erro():
    with pytest.raises(ValueError, match="original"):
        calcular_atualizacao(Decimal("-100.00"), 1)


def test_meses_negativo_levanta_erro():
    with pytest.raises(ValueError, match="meses"):
        calcular_atualizacao(Decimal("1000.00"), -1)
