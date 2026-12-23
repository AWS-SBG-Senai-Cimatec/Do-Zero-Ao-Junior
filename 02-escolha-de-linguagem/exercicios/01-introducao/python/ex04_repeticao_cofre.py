"""Exercício 04: Simulador de Cofre com Tentativas Limitadas."""

# Valores fixos ficam em MAIÚSCULAS por convenção da PEP 8.
# Senha no código serve só para o exercício: em um sistema real, nunca.
SENHA_CORRETA = "cimatec2026"
MAX_TENTATIVAS = 3

# --- Parte A: validação da senha com while ---
tentativas_usadas = 0
acesso_liberado = False

# O laço continua enquanto a senha não foi acertada E ainda há tentativas.
while not acesso_liberado and tentativas_usadas < MAX_TENTATIVAS:
    senha = input(f"Tentativa {tentativas_usadas + 1}: ")
    tentativas_usadas += 1

    if senha == SENHA_CORRETA:
        acesso_liberado = True
    else:
        restantes = MAX_TENTATIVAS - tentativas_usadas
        if restantes > 1:
            print(f"Senha incorreta. Restam {restantes} tentativas.")
        elif restantes == 1:
            print("Senha incorreta. Resta 1 tentativa.")

# --- Parte B: processamento com for ---
if not acesso_liberado:
    print("Acesso bloqueado!")
else:
    print("Acesso liberado!")

    numero = int(input("Número N: "))
    # O enunciado pede um inteiro positivo, então repetimos até receber um.
    while numero <= 0:
        numero = int(input("Digite um número maior que zero: "))

    soma_pares = 0
    quantidade_impares = 0

    # range() para antes do segundo valor. O + 1 inclui o próprio N.
    for valor in range(1, numero + 1):
        # % devolve o resto da divisão: resto 0 por 2 significa par.
        if valor % 2 == 0:
            soma_pares += valor
        else:
            quantidade_impares += 1

    print(f"Soma dos pares (1 a {numero}): {soma_pares}")
    print(f"Quantidade de ímpares (1 a {numero}): {quantidade_impares}")
