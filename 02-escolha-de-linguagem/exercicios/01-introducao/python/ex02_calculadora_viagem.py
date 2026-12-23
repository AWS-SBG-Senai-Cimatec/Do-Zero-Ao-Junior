"""Exercício 02: custo e duração de uma viagem de carro."""

distancia = float(input("Distância (km): "))
consumo = float(input("Consumo médio (km/L): "))
preco_litro = float(input("Preço do litro (R$): "))
velocidade = int(input("Velocidade média (km/h): "))

# Cálculos pedidos no enunciado
litros = distancia / consumo
custo_total = litros * preco_litro
tempo_horas = distancia / velocidade

# :.2f mostra o número com 2 casas decimais
print(f"Litros necessários: {litros:.2f} L")
print(f"Custo total: R$ {custo_total:.2f}")
print(f"Tempo estimado: {tempo_horas:.2f} horas")
