"""Exercício 01: Cartão de Apresentação no Terminal."""

# input() sempre devolve texto (str). Para nome e linguagem isso já basta.
nome = input("Nome: ")

# Idade é um número inteiro, então o texto digitado passa por int().
idade = int(input("Idade: "))

linguagem = input("Linguagem: ")

# Horas pode ter casa decimal (ex.: 6.5), por isso float() em vez de int().
horas_por_semana = float(input("Horas/semana: "))

# A f-string (o f antes das aspas) troca cada {variavel} pelo seu valor.
print()
print("=== Cadastro na Trilha ===")
print(f"Estudante: {nome} ({idade} anos)")
print(f"Trilha escolhida: {linguagem}")
print(f"Meta semanal: {horas_por_semana} horas de estudo")
print(f"Bem-vinda, {nome}! Bons estudos!")
