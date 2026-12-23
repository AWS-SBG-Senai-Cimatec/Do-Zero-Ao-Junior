"""Exercício 03: Sistema de Avaliação e Aprovação Escolar."""

nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))
frequencia = float(input("Frequência (%): "))

# Python permite encadear comparações: 0 <= nota <= 10 é o mesmo que
# nota >= 0 and nota <= 10.
notas_validas = 0 <= nota1 <= 10 and 0 <= nota2 <= 10 and 0 <= nota3 <= 10
frequencia_valida = 0 <= frequencia <= 100

if not (notas_validas and frequencia_valida):
    print("Dados inválidos")
else:
    # Os parênteses são necessários: sem eles, só a nota3 seria dividida.
    media = (nota1 + nota2 + nota3) / 3

    # A ordem importa, porque só o primeiro bloco verdadeiro é executado.
    # A falta vem antes de tudo, pois reprova independentemente da média.
    if frequencia < 75:
        situacao = "Reprovado por falta"
    elif media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        # Aqui a média já é menor que 7, então não precisa testar de novo.
        situacao = "Recuperação"
    else:
        situacao = "Reprovado por nota"

    print(f"Média: {media:.2f} — Situação: {situacao}")
