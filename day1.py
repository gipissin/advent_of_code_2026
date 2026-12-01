numeros = []

def adicionar_input():
    with open("input.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            numeros.append(int(linha.strip()))
    return numeros


def percorrer_id(numeros):
    frequencia_id = {}

    for numero in numeros:
        if numero in frequencia_id:
            frequencia_id[numero] += 1
        else:
            frequencia_id[numero] = 1

    return frequencia_id


numeros = adicionar_input()
frequencia = percorrer_id(numeros)


def maiores_valores():
    quantidades = list(frequencia.values())
    quantidades.sort(reverse=True)

    tres_maiores = quantidades[:3]

    ids_selecionados = []

    for numero, quantidade in frequencia.items():
        if quantidade in tres_maiores:
            ids_selecionados.append(numero)

    resultado = ids_selecionados[0] * ids_selecionados[1] * ids_selecionados[2]

    print(resultado)

def menores_valores():
    quantidades = list(frequencia.values())
    quantidades.sort()

    tres_menores = quantidades[:3]

    ids_selecionados = []

    for numero, quantidade in frequencia.items():
        if quantidade in tres_menores:
            ids_selecionados.append(numero)

    resultado = ids_selecionados[0] * ids_selecionados[1] * ids_selecionados[2]

    print(resultado)

menores_valores()