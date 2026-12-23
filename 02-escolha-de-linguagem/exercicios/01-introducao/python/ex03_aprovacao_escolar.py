"""Exercício 03: situação final de um estudante."""

nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))
frequencia = float(input("Frequência (%): "))

# Comparações encadeadas verificam os intervalos permitidos
notas_validas = 0 <= nota1 <= 10 and 0 <= nota2 <= 10 and 0 <= nota3 <= 10

if not notas_validas or not 0 <= frequencia <= 100:
    print("Dados inválidos")
else:
    media = (nota1 + nota2 + nota3) / 3

    # A falta reprova independentemente da média
    if frequencia < 75:
        situacao = "Reprovado por falta"
    elif media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado por nota"

    print(f"Média: {media:.2f} — Situação: {situacao}")
