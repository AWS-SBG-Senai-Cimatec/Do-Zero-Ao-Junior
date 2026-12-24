"""Exercício 05: Gerenciador de Notas com Listas Dinâmicas."""

CODIGO_DE_PARADA = -1

# A lista começa vazia e cresce a cada append(), sem tamanho definido antes.
notas = []

print("Digite as notas da turma (-1 para encerrar).")

# Não sabemos quantas notas virão, então o laço só termina no break.
while True:
    nota = float(input("Nota: "))

    if nota == CODIGO_DE_PARADA:
        break

    # Nota fora do intervalo não entra na lista; continue volta ao início.
    if nota < 0 or nota > 10:
        print("Nota inválida. Digite um valor de 0 a 10.")
        continue

    notas.append(nota)

print()

# len() conta os itens. Sem esta verificação, a média dividiria por zero.
if len(notas) == 0:
    print("A lista está vazia: nenhuma nota válida foi informada.")
else:
    # sorted() cria uma nova lista e preserva a ordem original de notas.
    # Já notas.sort() mudaria a própria lista.
    notas_ordenadas = sorted(notas)
    media = sum(notas) / len(notas)

    acima_da_media = 0
    for nota in notas:
        if nota > media:
            acima_da_media += 1

    print(f"Notas cadastradas: {notas}")
    print(f"Ordenadas: {notas_ordenadas}")
    print(f"Total: {len(notas)} | Média: {media:.2f}")
    print(f"Maior nota: {max(notas):.2f} | Menor nota: {min(notas):.2f}")
    print(f"Notas acima da média: {acima_da_media}")
