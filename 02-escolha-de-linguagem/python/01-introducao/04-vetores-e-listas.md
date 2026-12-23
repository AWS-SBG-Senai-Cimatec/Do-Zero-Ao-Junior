# Python (Introdução): Vetores, Listas e Matrizes Multidimensionais

> 📚 Antes, leia o conceito geral: [Vetores, Listas e Matrizes](../../conceitos/01-introducao/03-vetores-listas-e-matrizes.md).

## 📋 Listas

No Python, o papel do vetor é feito pela `list`, que cresce e diminui quando você precisa.

```python
frutas = ["maçã", "banana", "uva"]

print(len(frutas))  # 3: quantidade de itens
print(frutas[0])    # maçã: o índice começa em 0
print(frutas[-1])   # uva: o último
print(frutas[-2])   # banana: o penúltimo

# Acessar uma posição que não existe gera IndexError
try:
    print(frutas[10])
except IndexError:
    print("Essa posição não existe")
```

## ✂️ Fatiamento (slicing)

O formato é `lista[inicio:fim:passo]`, e o `fim` não entra no resultado.

```python
numeros = [10, 20, 30, 40, 50]

print(numeros[1:4])   # [20, 30, 40]
print(numeros[:2])    # [10, 20]
print(numeros[::2])   # [10, 30, 50]
print(numeros[::-1])  # [50, 40, 30, 20, 10]: invertida
```

## 🧰 Métodos nativos

```python
notas = [7, 9, 5]

notas.append(8)          # adiciona no fim
notas.insert(0, 10)      # insere na posição 0
notas.remove(5)          # remove o primeiro 5
ultima = notas.pop()     # remove e devolve o último
print(ultima)            # 8

print(notas.index(9))    # 2: posição do 9
print(notas.count(7))    # 1: quantas vezes aparece

print(sorted(notas))     # [7, 9, 10]: cria uma cópia ordenada
notas.sort()             # ordena a própria lista
notas.reverse()          # inverte a própria lista
print(notas)             # [10, 9, 7]

notas.clear()            # esvazia a lista
print(notas)             # []
```

## ⚠️ Cópia vs. referência

`b = a` não copia a lista: os dois nomes apontam para a mesma.

```python
a = [1, 2, 3]
b = a          # mesma lista
c = a.copy()   # cópia separada

b.append(4)

print(a)  # [1, 2, 3, 4]: mudou junto com b
print(c)  # [1, 2, 3]: continua igual
```

## 🔲 Matrizes

Uma matriz é uma lista de listas, acessada com `matriz[linha][coluna]`.

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

print(matriz[1][2])  # 6: linha 1, coluna 2

# O for de fora percorre as linhas e o de dentro, os valores
for linha in matriz:
    for valor in linha:
        print(valor, end=" ")
    print()  # pula a linha
```

## ⚡ List comprehension

Um jeito curto de criar listas.

```python
quadrados = [n ** 2 for n in range(1, 6)]
print(quadrados)  # [1, 4, 9, 16, 25]

pares = [n for n in range(10) if n % 2 == 0]
print(pares)      # [0, 2, 4, 6, 8]
```

## 📚 Referências

- [CS50's Introduction to Programming with Python (Weeks 2 e 4)](https://pll.harvard.edu/course/cs50s-introduction-programming-python)
- [Curso Python: Listas (Gustavo Guanabara)](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6)
- [Tutorial oficial: Estruturas de Dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html)
