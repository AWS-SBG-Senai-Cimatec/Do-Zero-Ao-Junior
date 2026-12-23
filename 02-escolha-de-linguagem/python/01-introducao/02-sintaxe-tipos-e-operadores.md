# Python (Introdução): Sintaxe Básica, Tipos Primitivos e Operadores

> 📚 Antes, leia o conceito geral: [Tipos Primitivos e Operadores](../../conceitos/01-introducao/01-tipos-primitivos-e-operadores.md). Aqui vamos ver como isso funciona no Python.

## ✍️ Sintaxe

No Python, quem organiza os blocos é a **indentação** (4 espaços, como recomenda a PEP 8). Não precisa de `;` nem de `{}`, e os nomes seguem o padrão `snake_case`.

```python
# Comentário de uma linha
"""
Texto entre três aspas pode ocupar várias linhas.
É muito usado para documentar o código.
"""

nota_final = 8  # snake_case

if nota_final >= 7:
    print("Aprovado")  # 4 espaços: está dentro do if
```

## 🔒 Tipagem dinâmica e forte

**Dinâmica:** você não declara o tipo. **Forte:** o Python não mistura tipos por conta própria.

```python
valor = 10
print(type(valor))  # <class 'int'>

valor = "dez"       # a mesma variável agora guarda um texto
print(type(valor))  # <class 'str'>

# Somar número com texto dá erro
try:
    print(10 + "5")
except TypeError:
    print("Não dá para somar int com str")
```

## 📦 Tipos primitivos e conversões

```python
idade = 20          # int: número inteiro
altura = 1.65       # float: número decimal
estudante = True    # bool: True ou False
nome = "Ana"        # str: texto

# Conversões
print(int("42"))     # 42
print(float("3.5"))  # 3.5
print(str(100))      # 100 (agora é texto)
print(bool(""))      # False: texto vazio
print(bool("oi"))    # True: texto com conteúdo
```

## 💬 Entrada e saída

Atenção: o `input()` **sempre devolve texto**, mesmo que você digite um número.

```python
nome = input("Seu nome: ")
idade = int(input("Sua idade: "))  # converte para número

# f-string: coloca variáveis dentro do texto
print(f"Olá, {nome}! Ano que vem você terá {idade + 1} anos.")
```

## ➗ Operadores

### Aritméticos

```python
print(7 + 2)   # 9    soma
print(7 - 2)   # 5    subtração
print(7 * 2)   # 14   multiplicação
print(7 / 2)   # 3.5  divisão (sempre devolve float)
print(7 // 2)  # 3    divisão inteira (arredonda para baixo)
print(7 % 2)   # 1    resto
print(7 ** 2)  # 49   potência
```

### Relacionais e lógicos

```python
idade = 20
tem_ingresso = False

# Relacionais: ==, !=, >, <, >=, <=
print(idade >= 18)  # True

# Lógicos: and, or, not
print(idade >= 18 and tem_ingresso)  # False
print(idade >= 18 or tem_ingresso)   # True
print(not tem_ingresso)              # True
```

### Atribuição composta

```python
pontos = 10
pontos += 5  # 15
pontos -= 3  # 12
pontos *= 2  # 24
print(pontos)
```

## 📚 Referências

- [CS50's Introduction to Programming with Python (Week 0)](https://pll.harvard.edu/course/cs50s-introduction-programming-python)
- [Curso Python: Tipos Primitivos e Operadores (Gustavo Guanabara)](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6)
- [Tutorial oficial do Python 3, capítulo 3](https://docs.python.org/pt-br/3/tutorial/introduction.html)
