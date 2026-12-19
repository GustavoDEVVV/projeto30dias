def calcular_desconto(valor, desconto):

    if valor <= 0:
        raise ValueError("O valor do produto deve ser maior que zero.")

    if desconto < 0 or desconto > 100:
        raise ValueError("O desconto deve estar entre 0 e 100.")

    valor_desconto = valor * (desconto / 100)
    valor_final = valor - valor_desconto

    return valor_final

try:
    valor = float(input("Digite o valor do produto: "))
    # Em python não precisamos colocar tipo o Scanner do java, pois o input() já retorna uma string, então precisamos converter para float ou int, dependendo do que queremos.
    desconto = float(input("Digite o percentual de desconto: "))

    valor_final = calcular_desconto(valor, desconto)

    print(f"O valor final do produto com desconto é: {valor_final:.2f}")

except ValueError as e:
    print(f"Erro: {e}")

# O try ele impede que o programa quebre caso o usuário digite um valor inválido, como uma letra ou um número negativo. Ele captura a exceção e imprime uma mensagem de erro amigável para o usuário.