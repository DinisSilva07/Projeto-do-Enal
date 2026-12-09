def calcular_retangulo(largura, altura):
    area = largura * altura
    perimetro = 2 * (largura + altura)
    return area, perimetro


def main():
    print("--- Calculadora de Retângulos ---")

    # Leitura dos dados do utilizador
    largura = float(input("Escreva a largura do retângulo: "))
    altura = float(input("Escreva a altura do retângulo: "))

    # Cálculo através da função
    area, perimetro = calcular_retangulo(largura, altura)

    # Apresentação dos resultados
    print("\nResultados:")
    print(f"Área: {area}")
    print(f"Perímetro: {perimetro}")


if __name__ == "__main__":
    main()