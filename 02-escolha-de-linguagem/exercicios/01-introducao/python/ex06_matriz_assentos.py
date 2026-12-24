"""Exercício 06: Mapa de Assentos com Matriz Bidimensional."""

FILEIRAS = 3
CADEIRAS = 4
TOTAL_RESERVAS = 3

# A matriz é uma lista de listas: cada lista de dentro é uma fileira.
# "L" = livre e "O" = ocupado.
assentos = []
for fileira in range(FILEIRAS):
    assentos.append(["L", "L", "L", "L"])

reservas_feitas = 0

# O contador só aumenta quando a reserva dá certo. Assim, se a pessoa
# errar, o programa pergunta de novo sem perder a reserva.
while reservas_feitas < TOTAL_RESERVAS:
    print(f"Reserva {reservas_feitas + 1} de {TOTAL_RESERVAS}")
    fileira = int(input("Fileira (0 a 2): "))
    cadeira = int(input("Cadeira (0 a 3): "))

    # Primeiro confere se a posição existe. Sem isso, 5 daria IndexError
    # e -1 pegaria o último item.
    if not (0 <= fileira < FILEIRAS and 0 <= cadeira < CADEIRAS):
        print("Posição inválida. Tente novamente.")
    elif assentos[fileira][cadeira] == "O":
        print("Assento já ocupado. Escolha outro.")
    else:
        assentos[fileira][cadeira] = "O"
        reservas_feitas += 1

print()
print("=== Mapa do Auditório ===")
print("    C0  C1  C2  C3")

ocupados = 0

# O for de fora passa pelas fileiras e o de dentro pelas cadeiras.
for fileira in range(FILEIRAS):
    print(f"F{fileira}", end="")  # end="" continua na mesma linha
    for cadeira in range(CADEIRAS):
        print(f" [ {assentos[fileira][cadeira]} ]", end="")
        if assentos[fileira][cadeira] == "O":
            ocupados += 1
    print()  # termina a linha da fileira

livres = FILEIRAS * CADEIRAS - ocupados

print()
print(f"Total ocupados: {ocupados} | Total livres: {livres}")
