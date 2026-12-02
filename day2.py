def adicionar_input():
    with open("input.txt", "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read().strip()
        instrucoes = list(conteudo)

    return instrucoes


def percorrer_cores(lista):
    sequencia = ["r", "o", "y", "g", "b", "v"]

    posicao_atual = sequencia.index("r")
    passos = 0

    for instrucao in lista:
        posicao_destino = sequencia.index(instrucao)

        distancia = (posicao_destino - posicao_atual) % 6

        if distancia == 0:
            distancia = 6

        passos += distancia
        posicao_atual = posicao_destino

    return passos


instrucoes = adicionar_input()
resultado = percorrer_cores(instrucoes)

print(resultado)