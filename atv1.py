def processar_numeros(numeros):
    resultado = []

    for numero in numeros:
        if numero % 2 == 0:  # verifica se é par
            dobro = numero * 2
            resultado.append(dobro)

    return resultado


def main():
    try:
        # recebendo números do usuário
        entrada = input("Digite números inteiros separados por espaço: ")

        # convertendo para lista de inteiros
        numeros = [int(n) for n in entrada.split()]

        # processando os números
        resultado = processar_numeros(numeros)

        # exibindo resultado
        print("Resultado:", resultado)

    except ValueError:
        print("Erro: digite apenas números inteiros válidos.")


if __name__ == "__main__":
    main()