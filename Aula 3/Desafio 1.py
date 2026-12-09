def calcular_imc(peso, altura):
    # Calcula o IMC e arredonda a 2 casas decimais
    imc = round(peso / (altura ** 2), 2)

    # Determina a categoria de acordo com as faixas de valor
    if imc < 18.5:
        categoria = 'Baixo peso'
    elif imc < 25.0:
        categoria = 'Peso normal'
    elif imc < 30.0:
        categoria = 'Excesso de peso'
    else:
        categoria = 'Obesidade'

    # Devolve a f-string no formato pretendido
    return f'IMC: {imc} - {categoria}'

print(calcular_imc(70, 1.75))
