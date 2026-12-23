# Python (Introdução): Estruturas Condicionais e de Repetição

> Este guia parte do conceito geral apresentado em [Estruturas Condicionais e de Repetição](../../conceitos/01-introducao/02-estruturas-condicionais-e-repeticao.md). O foco aqui é mostrar como essas ideias aparecem na sintaxe do Python, com exemplos curtos que podem ser facilmente executados.

Em Python, os blocos de código são definidos pela **indentação** e não por chaves. Toda estrutura de controle termina a linha de cabeçalho com dois pontos (`:`) e o bloco seguinte precisa estar indentado.

---

## 1. Estruturas condicionais

### 1.1 if, elif e else

O `if` executa um bloco quando a condição é verdadeira. O `elif` (contração de *else if*) testa novas condições em sequência, e o `else` cobre o que sobrou. Apenas o primeiro bloco verdadeiro é executado.

```python
nota = 7.5

if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    # Só chega aqui se nota < 7
    print("Recuperação")
else:
    # Só chega aqui se nota < 5
    print("Reprovado")
```

### 1.2 Operadores lógicos

Python usa as palavras `and`, `or` e `not` no lugar de `&&`, `||` e `!`.

```python
idade = 20
tem_documento = True

# and: as duas condições precisam ser verdadeiras
if idade >= 18 and tem_documento:
    print("Entrada liberada")

# not: inverte o valor lógico
if not tem_documento:
    print("Apresente um documento")
```

### 1.3 Comparações encadeadas

Uma particularidade do Python é permitir comparações encadeadas, parecidas com a notação matemática. Isso deixa o código mais curto e legível.

```python
nota = 8

# Forma comum em outras linguagens
if nota >= 0 and nota <= 10:
    print("Nota válida")

# Forma pythônica: comparação encadeada
if 0 <= nota <= 10:
    print("Nota válida")
else:
    print("Nota fora do intervalo")
```

### 1.4 Operador ternário

O ternário do Python escreve uma condição simples em uma única linha, no formato `valor_se_verdadeiro if condição else valor_se_falso`.

```python
idade = 17

# Atribui o texto de acordo com a condição
situacao = "maior de idade" if idade >= 18 else "menor de idade"
print(situacao)  # menor de idade
```

Vale usar o ternário apenas em casos simples. Quando há muitas condições, o `if/elif/else` tradicional é mais claro.

### 1.5 match / case (Python 3.10+)

Em outras linguagens é comum usar `switch / case` para comparar um valor com várias constantes. No Python, uma sequência de `if / elif / else` cumpre esse papel. Desde o Python 3.10 existe também o `match / case`, que compara um valor com vários padrões. Aqui fica apenas uma menção breve, pois o `if/elif/else` continua sendo a base.

```python
comando = "iniciar"

match comando:
    case "iniciar":
        print("Sistema iniciado")
    case "parar":
        print("Sistema parado")
    case _:
        # _ funciona como o "default" de outras linguagens
        print("Comando desconhecido")
```

---

## 2. Estruturas de repetição

### 2.1 while

O `while` repete o bloco enquanto a condição for verdadeira. É importante garantir que algo dentro do laço altere a condição, caso contrário ele nunca termina.

```python
contador = 1

while contador <= 5:
    print(f"Contagem: {contador}")
    contador += 1  # atualiza a variável para o laço terminar
```

### 2.2 Simulando do-while

Python não possui `do-while` nativo. A simulação usual é um `while True` com um `break` no final, o que garante que o bloco rode pelo menos uma vez.

```python
while True:
    # O corpo executa ao menos uma vez
    nota = float(input("Digite uma nota entre 0 e 10: "))

    # Condição de saída verificada no fim do bloco
    if 0 <= nota <= 10:
        break

    print("Valor inválido, tente novamente.")

print(f"Nota registrada: {nota}")
```

### 2.3 for com sequências

O `for` do Python percorre diretamente os elementos de uma sequência, como listas, strings e tuplas, sem precisar de um índice manual.

```python
frutas = ["maçã", "banana", "laranja"]

# Percorre cada elemento da lista
for fruta in frutas:
    print(fruta)

# Strings também são sequências
for letra in "Python":
    print(letra)
```

### 2.4 for com range()

A função `range()` gera uma sequência de números inteiros e possui três formatos. O valor final (`stop`) nunca é incluído.

**Formato 1: `range(stop)`**, que começa em 0 e vai até `stop - 1`.

```python
# 0, 1, 2, 3, 4
for i in range(5):
    print(i)
```

**Formato 2: `range(start, stop)`**, que começa em `start` e vai até `stop - 1`.

```python
# 1, 2, 3, 4, 5
for i in range(1, 6):
    print(i)
```

**Formato 3: `range(start, stop, step)`**, que define também o tamanho do passo.

```python
# Números pares de 0 a 10
for i in range(0, 11, 2):
    print(i)

# Contagem regressiva: o passo pode ser negativo
for i in range(10, 0, -3):
    print(i)  # 10, 7, 4, 1
```

---

## 3. Controle de fluxo: break e continue

O `break` encerra o laço imediatamente. O `continue` pula o restante da iteração atual e segue para a próxima.

```python
# break: interrompe o laço ao encontrar o valor procurado
for numero in range(1, 11):
    if numero == 4:
        print("Encontrei o 4, saindo do laço")
        break
    print(numero)  # imprime 1, 2, 3
```

```python
# continue: ignora os números pares e imprime só os ímpares
for numero in range(1, 8):
    if numero % 2 == 0:
        continue  # volta para o início do for
    print(numero)  # imprime 1, 3, 5, 7
```

---

## 4. Referências

- [CS50’s Introduction to Programming with Python (Weeks 1 e 2)](https://pll.harvard.edu/course/cs50s-introduction-programming-python)
- [Curso Python: Estruturas de Controle (Gustavo Guanabara)](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6)
- Tutorial Oficial do Python 3, Controle de Fluxo: https://docs.python.org/pt-br/3/tutorial/controlflow.html
