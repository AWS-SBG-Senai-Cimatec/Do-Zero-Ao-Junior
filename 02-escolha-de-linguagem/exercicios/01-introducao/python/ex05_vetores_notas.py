"""Exercício 05: gerenciador de notas com lista dinâmica."""

notas = []

# Lê notas até o usuário digitar -1
while True:
    nota = float(input("Digite uma nota (-1 para parar): "))
    if nota == -1:
        break
    if 0 <= nota <= 10:
        notas.append(nota)
    else:
        print("Nota inválida. Use um valor de 0 a 10.")

if not notas:
    print("A lista de notas está vazia.")
else:
    media = sum(notas) / len(notas)

    # Conta quantas notas ficaram acima da média
    acima_da_media = 0
    for nota in notas:
        if nota > media:
            acima_da_media += 1

    print(f"Notas cadastradas: {notas}")
    # sorted() cria uma cópia ordenada e mantém a original
    print(f"Ordenadas: {sorted(notas)}")
    print(f"Total: {len(notas)} | Média: {media:.2f}")
    print(f"Maior nota: {max(notas):.2f} | Menor nota: {min(notas):.2f}")
    print(f"Notas acima da média: {acima_da_media}")
