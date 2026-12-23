"""Exercício 04: cofre com tentativas limitadas e estatísticas."""

SENHA = "cimatec2026"
tentativas = 3
acesso_liberado = False

# Parte A: no máximo 3 tentativas
while tentativas > 0:
    if input("Digite a senha: ") == SENHA:
        acesso_liberado = True
        print("Acesso liberado!")
        break

    tentativas -= 1
    if tentativas > 0:
        palavra = "tentativas" if tentativas > 1 else "tentativa"
        verbo = "Restam" if tentativas > 1 else "Resta"
        print(f"Senha incorreta. {verbo} {tentativas} {palavra}.")

if not acesso_liberado:
    print("Acesso bloqueado!")
else:
    # Parte B: pede até receber um número positivo
    numero = int(input("Digite um número inteiro positivo: "))
    while numero <= 0:
        numero = int(input("O número deve ser positivo: "))

    soma_pares = 0
    quantidade_impares = 0

    # range não inclui o final, por isso numero + 1
    for atual in range(1, numero + 1):
        if atual % 2 == 0:
            soma_pares += atual
        else:
            quantidade_impares += 1

    print(f"Soma dos pares (1 a {numero}): {soma_pares}")
    print(f"Quantidade de ímpares (1 a {numero}): {quantidade_impares}")
