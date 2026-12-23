"""Exercício 04: Simulador de Cofre com Tentativas Limitadas."""

# Nomes em maiúsculas indicam valores que não mudam durante o programa.
SENHA_CORRETA = "cimatec2026"
MAX_TENTATIVAS = 3

# --- Parte A: senha com while ---
tentativa = 1
acesso_liberado = False

while tentativa <= MAX_TENTATIVAS:
    senha = input(f"Tentativa {tentativa}: ")

    if senha == SENHA_CORRETA:
        acesso_liberado = True
        break  # acertou, então não precisa pedir de novo

    restantes = MAX_TENTATIVAS - tentativa
    if restantes > 1:
        print(f"Senha incorreta. Restam {restantes} tentativas.")
    elif restantes == 1:
        print("Senha incorreta. Resta 1 tentativa.")

    tentativa += 1

# --- Parte B: contas com for ---
if acesso_liberado:
    print("Acesso liberado!")

    numero = int(input("Número N: "))
    # O enunciado pede um número positivo, então repete até receber um.
    while numero <= 0:
        numero = int(input("Digite um número maior que zero: "))

    soma_pares = 0
    quantidade_impares = 0

    # O range() para antes do último número, por isso o + 1.
    for valor in range(1, numero + 1):
        # Se o resto da divisão por 2 for 0, o número é par.
        if valor % 2 == 0:
            soma_pares += valor
        else:
            quantidade_impares += 1

    print(f"Soma dos pares (1 a {numero}): {soma_pares}")
    print(f"Quantidade de ímpares (1 a {numero}): {quantidade_impares}")
else:
    print("Acesso bloqueado!")
