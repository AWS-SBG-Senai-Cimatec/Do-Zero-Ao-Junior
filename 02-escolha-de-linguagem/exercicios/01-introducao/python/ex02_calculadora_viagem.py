"""Exercício 02: Calculadora de Viagem e Conversão de Tipos."""

# Cada entrada é convertida para o tipo pedido no enunciado.
# Em Python o separador decimal é o ponto: 12.5, e não 12,5.
distancia_km = float(input("Distância (km): "))
consumo_km_por_litro = float(input("Consumo (km/L): "))
preco_por_litro = float(input("Preço/L (R$): "))
velocidade_media = int(input("Velocidade média (km/h): "))

# Consumo e velocidade são divisores. Como não existe divisão por zero,
# verificamos os dois antes de fazer qualquer conta.
if consumo_km_por_litro <= 0 or velocidade_media <= 0:
    print("Consumo e velocidade precisam ser maiores que zero.")
else:
    litros = distancia_km / consumo_km_por_litro
    custo_total = litros * preco_por_litro

    # Em Python, / sempre gera um resultado decimal, mesmo entre inteiros.
    # A divisão que descarta a parte decimal é a //.
    tempo_horas = distancia_km / velocidade_media

    # :.2f mostra o número com 2 casas decimais. Só a exibição muda:
    # a variável continua guardando o valor completo.
    print()
    print(f"Litros necessários: {litros:.2f} L")
    print(f"Custo total: R$ {custo_total:.2f}")
    print(f"Tempo estimado: {tempo_horas:.2f} horas")
