"""Exercício 01: cartão de apresentação no terminal."""

# input() devolve texto, então convertemos o que for número
nome = input("Nome completo: ")
idade = int(input("Idade: "))
linguagem = input("Linguagem escolhida: ")
horas_semana = float(input("Horas de estudo por semana: "))

# f-strings colocam as variáveis dentro do texto
print("=== Cadastro na Trilha ===")
print(f"Estudante: {nome} ({idade} anos)")
print(f"Trilha escolhida: {linguagem}")
print(f"Meta semanal: {horas_semana} horas de estudo")
print(f"Bem-vinda, {nome}! Bons estudos!")
