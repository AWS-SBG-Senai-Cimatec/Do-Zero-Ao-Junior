"""Exercício 06: mapa de assentos com matriz 3 x 4."""

FILEIRAS = 3
CADEIRAS = 4
RESERVAS = 3

# Cria a matriz com todos os assentos livres ('L')
mapa = [["L"] * CADEIRAS for _ in range(FILEIRAS)]

reservados = 0
while reservados < RESERVAS:
    print(f"Reserva {reservados + 1} de {RESERVAS}")
    fileira = int(input("Fileira (0 a 2): "))
    cadeira = int(input("Cadeira (0 a 3): "))

    # continue pede de novo sem contar a reserva
    if not (0 <= fileira < FILEIRAS and 0 <= cadeira < CADEIRAS):
        print("Posição inválida. Tente novamente.")
        continue
    if mapa[fileira][cadeira] == "O":
        print("Assento já ocupado. Tente novamente.")
        continue

    mapa[fileira][cadeira] = "O"
    reservados += 1

# Exibe o mapa em formato de grade
print("=== Mapa do Auditório ===")
print("    C0  C1  C2  C3")
for indice, linha in enumerate(mapa):
    assentos = " ".join(f"[ {assento} ]" for assento in linha)
    print(f"F{indice} {assentos}")

ocupados = sum(linha.count("O") for linha in mapa)
livres = FILEIRAS * CADEIRAS - ocupados
print(f"\nTotal ocupados: {ocupados} | Total livres: {livres}")
