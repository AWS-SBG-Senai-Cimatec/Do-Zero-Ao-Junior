"""Exercício 06: Mapa de Assentos com Matriz Bidimensional."""

FILEIRAS = 3
CADEIRAS = 4
TOTAL_RESERVAS = 3
LIVRE = "L"
OCUPADO = "O"

# Uma matriz é uma lista de listas: cada item de assentos é uma fileira.
# Criamos cada fileira dentro do laço para que sejam listas independentes.
# Com [[LIVRE] * 4] * 3, as três fileiras seriam a mesma lista na memória.
assentos = []
for _ in range(FILEIRAS):
    assentos.append([LIVRE] * CADEIRAS)

reservas_feitas = 0

# O contador só avança quando a reserva dá certo. Assim, um erro faz a
# pergunta se repetir sem gastar nenhuma das 3 reservas.
while reservas_feitas < TOTAL_RESERVAS:
    print(f"Reserva {reservas_feitas + 1} de {TOTAL_RESERVAS}")
    fileira = int(input(f"Fileira (0 a {FILEIRAS - 1}): "))
    cadeira = int(input(f"Cadeira (0 a {CADEIRAS - 1}): "))

    # Validar a posição vem primeiro: consultar um índice que não existe
    # causaria IndexError, e um negativo contaria a partir do fim da lista.
    if not (0 <= fileira < FILEIRAS and 0 <= cadeira < CADEIRAS):
        print("Posição inválida. Tente novamente.")
    elif assentos[fileira][cadeira] == OCUPADO:
        print("Assento já ocupado. Escolha outro.")
    else:
        assentos[fileira][cadeira] = OCUPADO
        reservas_feitas += 1

print()
print("=== Mapa do Auditório ===")

# end="" evita a quebra de linha, para imprimir tudo lado a lado.
print("  ", end="")
for coluna in range(CADEIRAS):
    print(f"  C{coluna}", end="")
print()

total_ocupados = 0

# Laços aninhados: o de fora percorre as fileiras; o de dentro, as cadeiras.
for linha in range(FILEIRAS):
    print(f"F{linha}", end="")
    for coluna in range(CADEIRAS):
        print(f" [ {assentos[linha][coluna]} ]", end="")
        if assentos[linha][coluna] == OCUPADO:
            total_ocupados += 1
    print()

total_livres = FILEIRAS * CADEIRAS - total_ocupados

print()
print(f"Total ocupados: {total_ocupados} | Total livres: {total_livres}")
