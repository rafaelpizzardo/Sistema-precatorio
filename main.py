"""Sistema de Precatórios - Ponto de entrada principal."""

from calculadora import calcular_atualizacao


def main():
    print("=== Sistema de Precatórios ===")
    valor = float(input("Informe o valor original do precatório: R$ "))
    meses = int(input("Informe o número de meses para atualização: "))

    resultado = calcular_atualizacao(valor, meses)
    print(f"\nValor atualizado: R$ {resultado:.2f}")


if __name__ == "__main__":
    main()
