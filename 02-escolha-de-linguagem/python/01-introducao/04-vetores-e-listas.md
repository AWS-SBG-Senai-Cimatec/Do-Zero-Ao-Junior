# Vetores, Listas e Matrizes em Python

> 📚 **Conhecimento prévio:** [Vetores, Listas Dinâmicas e Matrizes](../../conceitos/01-introducao/03-vetores-listas-e-matrizes.md)

Imagine que você está desenvolvendo um sistema responsável por armazenar as notas dos alunos de uma instituição de ensino. Conforme novos alunos são matriculados, torna-se necessário adicionar informações, atualizar registros e consultar dados já existentes.

Em Python, uma das principais estruturas utilizadas para trabalhar com conjuntos de informações é a lista (`list`), que permite armazenar e manipular diversos elementos de maneira dinâmica.

Ao longo deste material, vamos explorar como criar, acessar, modificar e organizar listas e matrizes utilizando os recursos nativos da linguagem Python.

---

## 🎯 Objetivos de Aprendizagem

Ao concluir este conteúdo, você será capaz de:

- Criar e manipular listas em Python.
- Acessar elementos utilizando índices positivos e negativos.
- Utilizar o fatiamento (*slicing*) para selecionar elementos.
- Aplicar os principais métodos nativos das listas.
- Compreender a diferença entre cópia e referência.
- Criar e percorrer matrizes multidimensionais.
- Utilizar expressões de *List Comprehension*.

---

## 1. Listas em Python

Em Python, uma lista (`list`) é uma estrutura de dados ordenada, mutável e de tamanho dinâmico.

Isso significa que podemos armazenar diversos elementos em uma sequência, modificar seus valores e adicionar ou remover informações durante a execução do programa.

Diferentemente dos vetores tradicionais de tamanho fixo, as listas em Python podem crescer ou diminuir conforme a necessidade.

### 1.1 Criando uma lista

Para criar uma lista, utilizamos colchetes `[]`, separando seus elementos por vírgulas.

```python
# Lista contendo as notas de cinco alunos
notas = [8.5, 7.0, 9.5, 6.0, 10.0]

# Exibe todos os elementos da lista
print(notas)
```

**Saída esperada:**

```text
[8.5, 7.0, 9.5, 6.0, 10.0]
```

Também é possível criar listas com diferentes tipos de dados ou iniciar uma lista vazia.

```python
# Lista de números inteiros
idades = [18, 20, 22, 25]

# Lista de textos
nomes = ["Bruno", "Ana", "Pedro"]

# Lista contendo diferentes tipos de dados
aluno = ["Bruno", 20, 8.5, True]

# Lista vazia
disciplinas = []

print(idades)
print(nomes)
print(aluno)
print(disciplinas)
```

> [!NOTE]
> Embora Python permita armazenar diferentes tipos de dados em uma mesma lista, manter elementos relacionados e de tipos semelhantes costuma facilitar a compreensão e a manipulação das informações.

### 1.2 Identificando o tamanho de uma lista

A função `len()` retorna a quantidade de elementos armazenados em uma estrutura.

```python
# Lista de alunos matriculados
alunos = ["Bruno", "Ana", "Pedro", "Julia", "Carlos"]

# Obtém a quantidade de alunos
quantidade = len(alunos)

print(f"Quantidade de alunos: {quantidade}")
```

**Saída esperada:**

```text
Quantidade de alunos: 5
```

Essa função é especialmente útil quando a quantidade de elementos pode variar durante a execução do programa.

---

## 2. Indexação de Listas

Cada elemento de uma lista possui uma posição identificada por um índice. Por meio desse índice, podemos acessar ou modificar um elemento específico sem precisar percorrer toda a estrutura.

Python oferece duas formas de indexação: positiva e negativa.

### 2.1 Indexação positiva

Na indexação positiva, a contagem começa em zero e segue da esquerda para a direita.

Considere a seguinte lista:

```python
# Lista de linguagens de programação
linguagens = ["Python", "Java", "C", "JavaScript", "Go"]

# Exibe a lista completa
print(linguagens)
```

Sua representação pode ser visualizada da seguinte maneira:

| Índice positivo | 0 | 1 | 2 | 3 | 4 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| Elemento | Python | Java | C | JavaScript | Go |

Para acessar individualmente esses elementos, utilizamos o nome da lista seguido do índice entre colchetes.

```python
linguagens = ["Python", "Java", "C", "JavaScript", "Go"]

# Acessa o primeiro elemento
print(linguagens[0])

# Acessa o terceiro elemento
print(linguagens[2])

# Acessa o quinto elemento
print(linguagens[4])
```

**Saída esperada:**

```text
Python
C
Go
```

### 2.2 Indexação negativa

Python também permite acessar elementos a partir do final da lista, utilizando índices negativos.

Nesse caso, o último elemento corresponde ao índice `-1`, o penúltimo ao índice `-2` e assim sucessivamente.

| Índice positivo | 0 | 1 | 2 | 3 | 4 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **Elemento** | Python | Java | C | JavaScript | Go |
| **Índice negativo** | -5 | -4 | -3 | -2 | -1 |

```python
linguagens = ["Python", "Java", "C", "JavaScript", "Go"]

# Acessa o último elemento
print(linguagens[-1])

# Acessa o penúltimo elemento
print(linguagens[-2])

# Acessa o primeiro elemento utilizando índice negativo
print(linguagens[-5])
```

**Saída esperada:**

```text
Go
JavaScript
Python
```

A indexação negativa é particularmente útil quando precisamos acessar os últimos registros de uma lista sem conhecer previamente sua quantidade de elementos.

### 2.3 Modificando elementos

Como as listas são estruturas mutáveis, podemos alterar os valores armazenados diretamente por meio de seus índices.

Imagine que a nota de um aluno tenha sido registrada incorretamente e precise ser corrigida.

```python
# Notas originalmente registradas
notas = [8.5, 7.0, 9.5, 6.0, 10.0]

# Corrige a nota do segundo aluno
notas[1] = 8.0

# Exibe a lista atualizada
print(notas)
```

**Saída esperada:**

```text
[8.5, 8.0, 9.5, 6.0, 10.0]
```

Observe que apenas o elemento correspondente ao índice `1` foi modificado. Os demais permaneceram inalterados.

### 2.4 Acesso fora dos limites (IndexError)

Ao tentar acessar uma posição inexistente em uma lista, Python gera uma exceção chamada `IndexError`.

Considere uma lista contendo três elementos:

```python
alunos = ["Bruno", "Ana", "Pedro"]

# Tenta acessar uma posição inexistente
try:
    print(alunos[3])
except IndexError:
    print("Erro: posição inexistente na lista.")
```

**Saída esperada:**

```text
Erro: posição inexistente na lista.
```

Embora a lista possua três elementos, seus índices positivos válidos são `0`, `1` e `2`.

Uma maneira de evitar esse problema é verificar se o índice desejado está dentro dos limites da lista antes de realizar o acesso.

```python
alunos = ["Bruno", "Ana", "Pedro"]
indice = 3

# Verifica se o índice positivo ou negativo é válido
if -len(alunos) <= indice < len(alunos):
    print(alunos[indice])
else:
    print("Índice fora dos limites da lista.")
```

> [!WARNING]
> Em uma lista com `n` elementos, os índices positivos válidos variam de `0` até `n - 1`, enquanto os índices negativos válidos variam de `-n` até `-1`. Uma lista vazia não possui índices válidos.

---

## 3. Fatiamento de Listas (Slicing)

Imagine que uma universidade possui uma lista com centenas de alunos matriculados e deseja consultar apenas os dez primeiros registros. Acessar cada elemento individualmente seria uma tarefa repetitiva e pouco prática.

Para situações como essa, Python oferece um recurso chamado **fatiamento** (*slicing*), que permite selecionar uma parte de uma sequência utilizando seus índices.

O fatiamento de uma lista retorna uma nova lista contendo os elementos selecionados, preservando a estrutura original.

### 3.1 Estrutura do fatiamento

A sintaxe utilizada é:

```python
# Exemplo da estrutura lista[inicio:fim:passo]
lista = [10, 20, 30, 40, 50, 60]
inicio = 1
fim = 5
passo = 2

print(lista[inicio:fim:passo])
```

Cada parâmetro possui uma função específica:

| Parâmetro | Descrição |
|---|---|
| `inicio` | Índice a partir do qual a seleção começa. |
| `fim` | Índice em que a seleção termina, sem incluí-lo. |
| `passo` | Intervalo entre os elementos selecionados. |

Esses três parâmetros são opcionais. Quando omitidos, Python utiliza valores padrão de acordo com a direção do percurso.

### 3.2 Selecionando um intervalo de elementos

Considere uma lista contendo sete números inteiros:

| Índice | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Valor | 10 | 20 | 30 | 40 | 50 | 60 | 70 |

```python
numeros = [10, 20, 30, 40, 50, 60, 70]

# Seleciona os elementos dos índices 1, 2 e 3
resultado = numeros[1:4]

print(resultado)
```

**Saída esperada:**

```text
[20, 30, 40]
```

Observe que o elemento localizado no índice `4` não foi incluído no resultado.

> [!IMPORTANT]
> No fatiamento, o índice inicial é inclusivo e o índice final é exclusivo. Portanto, `numeros[1:4]` seleciona os elementos a partir do índice 1 até o índice imediatamente anterior ao 4.

### 3.3 Omitindo os índices inicial e final

Podemos omitir determinados parâmetros para simplificar a seleção dos elementos.

```python
numeros = [10, 20, 30, 40, 50, 60, 70]

# Seleciona os três primeiros elementos
print(numeros[:3])

# Seleciona os elementos a partir do índice 3
print(numeros[3:])

# Seleciona todos os elementos
print(numeros[:])
```

**Saída esperada:**

```text
[10, 20, 30]
[40, 50, 60, 70]
[10, 20, 30, 40, 50, 60, 70]
```

### 3.4 Utilizando o parâmetro de passo

O parâmetro `passo` determina de quantas em quantas posições a lista será percorrida.

Por padrão, esse valor é igual a `1`, fazendo com que os elementos sejam selecionados consecutivamente.

```python
numeros = [10, 20, 30, 40, 50, 60, 70]

# Percorre a lista de duas em duas posições
print(numeros[::2])

# Percorre a lista de três em três posições
print(numeros[::3])

# Inicia no índice 1 e avança duas posições por vez
print(numeros[1:6:2])
```

**Saída esperada:**

```text
[10, 30, 50, 70]
[10, 40, 70]
[20, 40, 60]
```

> [!WARNING]
> O parâmetro de passo não pode ser igual a zero. Caso isso aconteça, Python gera uma exceção do tipo `ValueError`.

### 3.5 Invertendo uma lista

Uma aplicação bastante comum do fatiamento é a inversão da ordem dos elementos.

Para isso, utilizamos um passo negativo igual a `-1`, fazendo com que a lista seja percorrida do último elemento até o primeiro.

```python
nomes = ["Bruno", "Ana", "Pedro", "Julia"]

# Cria uma nova lista com a ordem invertida
nomes_invertidos = nomes[::-1]

print("Lista original:", nomes)
print("Lista invertida:", nomes_invertidos)
```

**Saída esperada:**

```text
Lista original: ['Bruno', 'Ana', 'Pedro', 'Julia']
Lista invertida: ['Julia', 'Pedro', 'Ana', 'Bruno']
```

Observe que a lista original permanece inalterada, pois o fatiamento cria uma nova lista.

### 3.6 Aplicação prática: histórico de compras

Imagine um sistema de comércio eletrônico que armazena as compras realizadas por um cliente em ordem cronológica.

Para apresentar as três compras mais recentes, podemos utilizar o fatiamento com índices negativos.

```python
compras = [
    "Teclado",
    "Mouse",
    "Monitor",
    "Headset",
    "Webcam",
    "Microfone"
]

# Seleciona as três últimas compras
ultimas_compras = compras[-3:]

# Apresenta as compras da mais recente para a mais antiga
print(ultimas_compras[::-1])
```

**Saída esperada:**

```text
['Microfone', 'Webcam', 'Headset']
```

Essa abordagem permite consultar os registros mais recentes independentemente da quantidade total de compras armazenadas.

### 3.7 Resumo das operações de fatiamento

Considerando a lista `numeros = [10, 20, 30, 40, 50]`:

| Expressão | Resultado | Finalidade |
|---|---|---|
| `numeros[:3]` | `[10, 20, 30]` | Três primeiros elementos |
| `numeros[2:]` | `[30, 40, 50]` | Do índice 2 até o final |
| `numeros[1:4]` | `[20, 30, 40]` | Intervalo específico |
| `numeros[::2]` | `[10, 30, 50]` | Elementos alternados |
| `numeros[-2:]` | `[40, 50]` | Dois últimos elementos |
| `numeros[::-1]` | `[50, 40, 30, 20, 10]` | Ordem invertida |
| `numeros[:]` | `[10, 20, 30, 40, 50]` | Cópia superficial da lista |

> [!TIP]
> Diferentemente do acesso individual por índice, o fatiamento permite utilizar limites maiores que o tamanho da lista sem gerar um `IndexError`. Python ajusta automaticamente os limites da seleção.

---

## 4. Métodos Nativos de Listas

Durante o desenvolvimento de um programa, frequentemente precisamos adicionar, remover, localizar ou reorganizar informações armazenadas em uma lista.

Para facilitar essas operações, Python disponibiliza métodos nativos que permitem manipular os elementos de uma lista sem a necessidade de implementar manualmente cada operação.

Os métodos são acessados utilizando o nome da lista, seguido de um ponto (`.`) e do nome do método.

### 4.1 Adicionando elementos com append()

O método `append()` adiciona um elemento ao final da lista.

Imagine um sistema de cadastro no qual novos alunos são matriculados em uma turma.

```python
alunos = ["Bruno", "Ana", "Pedro"]

# Adiciona uma nova aluna ao final da lista
alunos.append("Julia")

print(alunos)
```

**Saída esperada:**

```text
['Bruno', 'Ana', 'Pedro', 'Julia']
```

Observe que o novo elemento foi adicionado sem modificar a ordem dos elementos anteriores.

### 4.2 Inserindo elementos com insert()

O método `insert()` permite adicionar um elemento em uma posição específica da lista.

Para isso, informamos o índice desejado e o elemento que será inserido.

```python
alunos = ["Bruno", "Ana", "Pedro"]

# Insere Carlos na segunda posição
alunos.insert(1, "Carlos")

print(alunos)
```

**Saída esperada:**

```text
['Bruno', 'Carlos', 'Ana', 'Pedro']
```

Os elementos que ocupavam a posição escolhida e as posições seguintes foram deslocados para a direita.

| Índice | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Antes | Bruno | Ana | Pedro | — |
| Depois | Bruno | Carlos | Ana | Pedro |

Enquanto `append()` adiciona um elemento ao final da lista, `insert()` permite escolher sua posição de inserção.

### 4.3 Removendo elementos com pop()

O método `pop()` remove um elemento de determinada posição e retorna o valor removido.

Quando nenhum índice é informado, o último elemento da lista é removido.

```python
produtos = ["Teclado", "Mouse", "Monitor", "Headset"]

# Remove e armazena o último produto
removido = produtos.pop()

print("Produto removido:", removido)
print("Produtos restantes:", produtos)
```

**Saída esperada:**

```text
Produto removido: Headset
Produtos restantes: ['Teclado', 'Mouse', 'Monitor']
```

Também podemos informar o índice do elemento que desejamos remover.

```python
produtos = ["Teclado", "Mouse", "Monitor"]

# Remove o elemento localizado no índice 1
removido = produtos.pop(1)

print("Produto removido:", removido)
print(produtos)
```

**Saída esperada:**

```text
Produto removido: Mouse
['Teclado', 'Monitor']
```

> [!WARNING]
> Utilizar `pop()` em uma lista vazia ou informar um índice inexistente resulta em uma exceção `IndexError`.

### 4.4 Removendo elementos com remove()

O método `remove()` permite remover um elemento informando diretamente seu valor.

```python
frutas = ["Maçã", "Banana", "Uva", "Banana"]

# Remove a primeira ocorrência de Banana
frutas.remove("Banana")

print(frutas)
```

**Saída esperada:**

```text
['Maçã', 'Uva', 'Banana']
```

Quando existem elementos repetidos, apenas a primeira ocorrência é removida.

Caso o valor informado não exista na lista, Python gera uma exceção `ValueError`.

Uma maneira de evitar esse problema é utilizar o operador `in` para verificar se o elemento está presente.

```python
frutas = ["Maçã", "Banana", "Uva"]

# Verifica se a fruta existe antes de removê-la
if "Laranja" in frutas:
    frutas.remove("Laranja")
else:
    print("Fruta não encontrada.")
```

**Saída esperada:**

```text
Fruta não encontrada.
```

### 4.5 Localizando elementos com index()

O método `index()` retorna o índice da primeira ocorrência de determinado valor na lista.

```python
linguagens = ["Python", "Java", "C", "JavaScript"]

# Localiza a posição da linguagem Java
posicao = linguagens.index("Java")

print(f"Java está no índice {posicao}.")
```

**Saída esperada:**

```text
Java está no índice 1.
```

Esse método é útil quando conhecemos o valor de um elemento e precisamos descobrir sua posição.

> [!NOTE]
> Assim como `remove()`, o método `index()` gera uma exceção `ValueError` caso o elemento procurado não esteja presente na lista.

### 4.6 Contando ocorrências com count()

O método `count()` retorna a quantidade de vezes que determinado elemento aparece em uma lista.

Imagine um sistema responsável por contabilizar os votos de uma eleição estudantil.

```python
votos = ["Ana", "Bruno", "Ana", "Pedro", "Ana", "Bruno"]

# Contabiliza os votos de cada candidato
print("Ana:", votos.count("Ana"))
print("Bruno:", votos.count("Bruno"))
print("Pedro:", votos.count("Pedro"))
```

**Saída esperada:**

```text
Ana: 3
Bruno: 2
Pedro: 1
```

Caso o elemento procurado não exista, o método retorna `0`.

### 4.7 Ordenando elementos com sort()

O método `sort()` organiza os elementos modificando diretamente a lista original.

Por padrão, a ordenação é realizada em ordem crescente.

```python
notas = [8.5, 6.0, 9.5, 7.0, 10.0]

# Organiza as notas em ordem crescente
notas.sort()

print(notas)
```

**Saída esperada:**

```text
[6.0, 7.0, 8.5, 9.5, 10.0]
```

Para realizar uma ordenação decrescente, utilizamos o parâmetro `reverse=True`.

```python
notas = [8.5, 6.0, 9.5, 7.0, 10.0]

# Organiza as notas da maior para a menor
notas.sort(reverse=True)

print(notas)
```

**Saída esperada:**

```text
[10.0, 9.5, 8.5, 7.0, 6.0]
```

### 4.8 Ordenando elementos com sorted()

A função nativa `sorted()` permite ordenar os elementos e retornar uma nova lista, preservando a ordem da lista original.

```python
notas = [8.5, 6.0, 9.5, 7.0, 10.0]

# Cria uma nova lista ordenada
notas_ordenadas = sorted(notas)

print("Lista original:", notas)
print("Lista ordenada:", notas_ordenadas)
```

**Saída esperada:**

```text
Lista original: [8.5, 6.0, 9.5, 7.0, 10.0]
Lista ordenada: [6.0, 7.0, 8.5, 9.5, 10.0]
```

#### Diferença entre sort() e sorted()

| Característica | `sort()` | `sorted()` |
|---|---|---|
| Classificação | Método de lista | Função nativa |
| Modifica a lista original | Sim | Não |
| Retorno | `None` | Nova lista ordenada |
| Ordem decrescente | `reverse=True` | `reverse=True` |
| Aplicação | Listas | Objetos iteráveis |

> [!IMPORTANT]
> Uma operação como `notas = notas.sort()` faz com que a variável `notas` passe a armazenar `None`, pois o método modifica a lista diretamente e não retorna a lista ordenada.

### 4.9 Invertendo elementos com reverse()

O método `reverse()` inverte a ordem atual dos elementos, modificando diretamente a lista original.

```python
numeros = [30, 10, 50, 20, 40]

# Inverte a ordem atual dos elementos
numeros.reverse()

print(numeros)
```

**Saída esperada:**

```text
[40, 20, 50, 10, 30]
```

É importante compreender que inverter e ordenar são operações diferentes. A inversão apenas troca a orientação da sequência existente.

| Operação | Resultado |
|---|---|
| Lista original | `[30, 10, 50, 20, 40]` |
| `reverse()` | `[40, 20, 50, 10, 30]` |
| `sort()` | `[10, 20, 30, 40, 50]` |
| `sort(reverse=True)` | `[50, 40, 30, 20, 10]` |

Cada operação da tabela considera a mesma lista original como ponto de partida.

### 4.10 Removendo todos os elementos com clear()

O método `clear()` remove todos os elementos de uma lista, mantendo a estrutura disponível para receber novos valores.

Imagine um sistema de comércio eletrônico em que o usuário deseja esvaziar seu carrinho de compras.

```python
carrinho = ["Teclado", "Mouse", "Monitor"]

# Remove todos os produtos do carrinho
carrinho.clear()

print("Carrinho:", carrinho)
print("Quantidade de produtos:", len(carrinho))
```

**Saída esperada:**

```text
Carrinho: []
Quantidade de produtos: 0
```

### 4.11 Resumo dos métodos e funções

| Método ou função | Finalidade | Modifica a lista original? |
|---|---|:---:|
| `append()` | Adiciona um elemento ao final | Sim |
| `insert()` | Insere um elemento em determinada posição | Sim |
| `pop()` | Remove e retorna um elemento pelo índice | Sim |
| `remove()` | Remove a primeira ocorrência de um valor | Sim |
| `index()` | Localiza o índice de um elemento | Não |
| `count()` | Conta as ocorrências de um valor | Não |
| `sort()` | Ordena os elementos | Sim |
| `sorted()` | Retorna uma nova lista ordenada | Não |
| `reverse()` | Inverte a ordem dos elementos | Sim |
| `clear()` | Remove todos os elementos | Sim |

### 4.12 Aplicação prática: gerenciamento de um carrinho de compras

Agora que conhecemos os principais métodos de manipulação de listas, podemos combinar diferentes operações em uma mesma aplicação.

```python
# Inicializa um carrinho vazio
carrinho = []

# Adiciona produtos
carrinho.append("Mouse")
carrinho.append("Monitor")
carrinho.append("Teclado")
carrinho.append("Mouse")

# Consulta a quantidade de determinado produto
print("Quantidade de mouses:", carrinho.count("Mouse"))

# Remove uma unidade do produto
carrinho.remove("Mouse")

# Adiciona um produto na primeira posição
carrinho.insert(0, "Headset")

# Organiza os produtos em ordem alfabética
carrinho.sort()

# Exibe o estado atual do carrinho
print("Produtos:", carrinho)
print("Total de itens:", len(carrinho))

# Esvazia o carrinho após a conclusão da compra
carrinho.clear()

print("Carrinho após a compra:", carrinho)
```

**Saída esperada:**

```text
Quantidade de mouses: 2
Produtos: ['Headset', 'Monitor', 'Mouse', 'Teclado']
Total de itens: 4
Carrinho após a compra: []
```

Esse exemplo demonstra como diferentes operações podem ser combinadas para representar funcionalidades presentes em sistemas reais.

---

## 5. Mutabilidade, Referência e Cópia de Listas

Uma característica importante das listas em Python é a **mutabilidade**, ou seja, a capacidade de modificar seu conteúdo após a criação.

Essa característica permite adicionar, remover e atualizar elementos sem precisar criar uma nova lista a cada operação.

Entretanto, compreender como Python trabalha com referências é fundamental para evitar alterações inesperadas durante a execução de um programa.

### 5.1 O que é mutabilidade?

Um objeto mutável é aquele cujo conteúdo pode ser alterado após sua criação.

Considere o seguinte exemplo:

```python
# Criação de uma lista
numeros = [10, 20, 30]

# Modificação de um elemento
numeros[0] = 100

# Adição de um novo elemento
numeros.append(40)

print(numeros)
```

**Saída esperada:**

```text
[100, 20, 30, 40]
```

Nesse exemplo, modificamos diretamente o conteúdo da lista existente.

Em Python, existem objetos mutáveis e imutáveis.

| Tipo de dado | Exemplo | Mutável? |
|---|---|:---:|
| Inteiro (`int`) | `10` | Não |
| Decimal (`float`) | `8.5` | Não |
| Texto (`str`) | `"Python"` | Não |
| Tupla (`tuple`) | `(1, 2, 3)` | Não |
| Lista (`list`) | `[1, 2, 3]` | Sim |
| Dicionário (`dict`) | `{"nome": "Ana"}` | Sim |

### 5.2 Atribuição por referência

Um erro comum entre iniciantes é acreditar que atribuir uma lista a outra variável cria automaticamente uma cópia independente.

Observe o exemplo:

```python
# Lista original
a = [8, 6, 9]

# Ambas as variáveis referenciam a mesma lista
b = a

# Modificação realizada por meio da variável b
b[1] = 7

print("Lista A:", a)
print("Lista B:", b)
```

**Saída esperada:**

```text
Lista A: [8, 7, 9]
Lista B: [8, 7, 9]
```

Embora a alteração tenha sido realizada utilizando a variável `b`, o conteúdo acessado por `a` também foi alterado.

Isso acontece porque a atribuição `b = a` faz com que ambas as variáveis referenciem o mesmo objeto na memória.

#### Representação visual

```mermaid
flowchart LR
    A["Variável a"] --> C["Lista: 8, 7, 9"]
    B["Variável b"] --> C
```

Podemos imaginar essa situação como duas pessoas que possuem acesso ao mesmo documento compartilhado. Quando uma delas modifica o documento, a outra também consegue visualizar a alteração.

### 5.3 Criando uma cópia com copy()

Quando desejamos modificar uma lista sem alterar diretamente a estrutura original, podemos utilizar o método `copy()`.

```python
# Lista original
a = [8, 6, 9]

# Cria uma cópia superficial da lista
b = a.copy()

# Modifica apenas a segunda lista
b[1] = 7

print("Lista A:", a)
print("Lista B:", b)
```

**Saída esperada:**

```text
Lista A: [8, 6, 9]
Lista B: [8, 7, 9]
```

Nesse caso, cada variável referencia uma lista diferente.

#### Representação visual

```mermaid
flowchart LR
    A["Variável a"] --> C["Lista original: 8, 6, 9"]
    B["Variável b"] --> D["Lista copiada: 8, 7, 9"]
```

Também podemos criar uma cópia superficial utilizando o fatiamento apresentado anteriormente.

```python
original = [10, 20, 30]

# Cria uma cópia utilizando slicing
copia = original[:]

copia.append(40)

print("Original:", original)
print("Cópia:", copia)
```

**Saída esperada:**

```text
Original: [10, 20, 30]
Cópia: [10, 20, 30, 40]
```

### 5.4 Diferença entre igualdade e identidade

Python oferece dois operadores importantes para comparar objetos:

- `==`: verifica se os conteúdos são iguais.
- `is`: verifica se as variáveis referenciam o mesmo objeto.

```python
a = [10, 20, 30]
b = a
c = a.copy()

# Compara os conteúdos
print(a == b)
print(a == c)

# Compara a identidade dos objetos
print(a is b)
print(a is c)
```

**Saída esperada:**

```text
True
True
True
False
```

Embora as três variáveis apresentem inicialmente o mesmo conteúdo, apenas `a` e `b` referenciam o mesmo objeto.

### 5.5 Comparação entre as formas de atribuição

| Operação | Cria uma nova lista? | Compartilha a estrutura externa? |
|---|:---:|:---:|
| `b = a` | Não | Sim |
| `b = a.copy()` | Sim | Não |
| `b = a[:]` | Sim | Não |
| `b = list(a)` | Sim | Não |

> [!WARNING]
> O método `copy()` realiza uma cópia superficial (*shallow copy*). Quando uma lista contém outras listas, os elementos internos continuam sendo compartilhados. Essa característica exige atenção especial ao trabalhar com matrizes.

---

## 6. Matrizes Multidimensionais

Até o momento, trabalhamos com listas organizadas em uma única dimensão, nas quais cada elemento pode ser acessado utilizando um índice.

Entretanto, algumas situações exigem uma organização mais complexa das informações, envolvendo linhas e colunas.

Entre os exemplos do cotidiano, podemos destacar:

- Planilhas de notas escolares.
- Mapas de assentos de cinemas.
- Tabuleiros de jogos.
- Representações de imagens digitais.
- Tabelas de dados experimentais.

Em Python, podemos representar uma matriz utilizando uma lista que contém outras listas, estrutura conhecida como **lista aninhada** (*nested list*).

### 6.1 Criando uma matriz

Considere uma matriz composta por três linhas e três colunas, também conhecida como matriz 3 × 3.

```python
# Criação de uma matriz 3 x 3
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matriz)
```

**Saída esperada:**

```text
[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
```

Cada lista interna representa uma linha da matriz.

#### Representação visual

| | Coluna 0 | Coluna 1 | Coluna 2 |
|:---:|:---:|:---:|:---:|
| **Linha 0** | 1 | 2 | 3 |
| **Linha 1** | 4 | 5 | 6 |
| **Linha 2** | 7 | 8 | 9 |

Assim como nas listas convencionais, a indexação das linhas e colunas começa em zero.

### 6.2 Acessando elementos de uma matriz

Para acessar um elemento específico, utilizamos dois índices consecutivos.

A estrutura de acesso é `matriz[linha][coluna]`.

- O primeiro índice identifica a linha.
- O segundo índice identifica a coluna dentro daquela linha.

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Primeiro elemento da matriz
print(matriz[0][0])

# Elemento central
print(matriz[1][1])

# Último elemento da matriz
print(matriz[2][2])

# Segunda linha e terceira coluna
print(matriz[1][2])
```

**Saída esperada:**

```text
1
5
9
6
```

#### Mapeamento das coordenadas

| | Coluna 0 | Coluna 1 | Coluna 2 |
|---|---|---|---|
| Linha 0 | `[0][0]` | `[0][1]` | `[0][2]` |
| Linha 1 | `[1][0]` | `[1][1]` | `[1][2]` |
| Linha 2 | `[2][0]` | `[2][1]` | `[2][2]` |

### 6.3 Modificando elementos de uma matriz

Podemos modificar os valores armazenados em uma matriz utilizando suas coordenadas.

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Substitui o elemento central
matriz[1][1] = 100

# Exibe cada linha da matriz
for linha in matriz:
    print(linha)
```

**Saída esperada:**

```text
[1, 2, 3]
[4, 100, 6]
[7, 8, 9]
```

Apenas o elemento localizado na segunda linha e na segunda coluna foi alterado.

### 6.4 Identificando as dimensões de uma matriz

Podemos utilizar a função `len()` para identificar a quantidade de linhas e colunas.

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Identifica a quantidade de linhas
linhas = len(matriz)

# Identifica a quantidade de colunas da primeira linha
colunas = len(matriz[0])

print("Linhas:", linhas)
print("Colunas:", colunas)
print("Total de elementos:", linhas * colunas)
```

**Saída esperada:**

```text
Linhas: 3
Colunas: 3
Total de elementos: 9
```

> [!NOTE]
> Esse cálculo considera uma matriz não vazia e retangular, na qual todas as linhas possuem a mesma quantidade de elementos. Python também permite criar listas aninhadas com tamanhos diferentes.

### 6.5 Percorrendo matrizes com laços aninhados

Para acessar todos os elementos de uma matriz, podemos utilizar uma estrutura de repetição dentro de outra. Essa técnica é conhecida como **laço aninhado**.

O primeiro laço percorre as linhas, enquanto o segundo percorre os elementos de cada linha.

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Percorre cada linha da matriz
for linha in matriz:

    # Percorre cada elemento da linha atual
    for elemento in linha:
        print(elemento, end=" ")

    # Avança para a próxima linha
    print()
```

**Saída esperada:**

```text
1 2 3
4 5 6
7 8 9
```

O parâmetro `end=" "` permite exibir os elementos na mesma linha, separando-os por espaços.

Ao finalizar o percurso de cada linha, utilizamos `print()` para inserir uma quebra de linha.

### 6.6 Percorrendo uma matriz utilizando índices

Quando precisamos conhecer a posição de cada elemento durante o percurso, podemos combinar as funções `range()` e `len()`.

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Percorre os índices das linhas
for i in range(len(matriz)):

    # Percorre os índices das colunas
    for j in range(len(matriz[i])):
        print(f"matriz[{i}][{j}] = {matriz[i][j]}")
```

**Saída esperada:**

```text
matriz[0][0] = 1
matriz[0][1] = 2
matriz[0][2] = 3
matriz[1][0] = 4
matriz[1][1] = 5
matriz[1][2] = 6
matriz[2][0] = 7
matriz[2][1] = 8
matriz[2][2] = 9
```

Nesse exemplo, a variável `i` representa o índice da linha e a variável `j` representa o índice da coluna.

### 6.7 Aplicação prática: sistema de notas escolares

Imagine uma turma composta por três alunos, em que cada estudante realizou três avaliações.

Podemos organizar essas informações em uma matriz.

| Aluno | Avaliação 1 | Avaliação 2 | Avaliação 3 |
|---|:---:|:---:|:---:|
| Bruno | 8 | 7 | 9 |
| Ana | 6 | 8 | 7 |
| Pedro | 9 | 9 | 6 |

Utilizando laços aninhados, podemos calcular a média individual de cada estudante.

```python
alunos = ["Bruno", "Ana", "Pedro"]

# Cada linha representa as notas de um aluno
notas = [
    [8, 7, 9],
    [6, 8, 7],
    [9, 9, 6]
]

# Percorre os alunos
for i in range(len(notas)):
    soma = 0

    # Soma as notas do aluno atual
    for nota in notas[i]:
        soma += nota

    # Calcula a média individual
    media = soma / len(notas[i])

    print(f"{alunos[i]}: média {media:.2f}")
```

**Saída esperada:**

```text
Bruno: média 8.00
Ana: média 7.00
Pedro: média 8.00
```

Essa organização permite adicionar novos alunos e avaliações sem precisar criar uma variável individual para cada nota.

### 6.8 Cuidados ao copiar matrizes

Como vimos anteriormente, o método `copy()` realiza uma cópia superficial.

Em uma matriz, isso significa que a lista externa é copiada, mas as listas internas continuam sendo compartilhadas.

```python
original = [
    [1, 2],
    [3, 4]
]

# Cria uma cópia superficial
copia = original.copy()

# Modifica um elemento interno
copia[0][0] = 100

print("Original:", original)
print("Cópia:", copia)
```

**Saída esperada:**

```text
Original: [[100, 2], [3, 4]]
Cópia: [[100, 2], [3, 4]]
```

Para evitar esse comportamento em uma matriz de números, podemos copiar cada linha individualmente.

```python
original = [
    [1, 2],
    [3, 4]
]

# Cria uma nova lista externa
copia = []

# Copia cada linha individualmente
for linha in original:
    copia.append(linha.copy())

# Modifica apenas a matriz copiada
copia[0][0] = 100

print("Original:", original)
print("Cópia:", copia)
```

**Saída esperada:**

```text
Original: [[1, 2], [3, 4]]
Cópia: [[100, 2], [3, 4]]
```

> [!IMPORTANT]
> Ao trabalhar com estruturas aninhadas, é importante compreender quais objetos estão sendo copiados e quais continuam compartilhados entre as estruturas.

---

## 7. Introdução à List Comprehension

A *List Comprehension*, também conhecida como compreensão de listas, é um recurso de Python que permite criar listas a partir de sequências ou outros objetos iteráveis utilizando uma sintaxe compacta.

Esse recurso é especialmente útil para transformar elementos, aplicar condições e construir novas listas.

### 7.1 Utilizando estruturas de repetição tradicionais

Imagine que precisamos criar uma lista contendo o quadrado dos números de 1 a 5.

Utilizando uma estrutura de repetição convencional, podemos escrever:

```python
# Inicializa uma lista vazia
quadrados = []

# Calcula e armazena o quadrado de cada número
for numero in range(1, 6):
    quadrados.append(numero ** 2)

print(quadrados)
```

**Saída esperada:**

```text
[1, 4, 9, 16, 25]
```

### 7.2 Utilizando List Comprehension

A mesma operação pode ser realizada de maneira mais compacta.

```python
# Calcula o quadrado dos números de 1 a 5
quadrados = [numero ** 2 for numero in range(1, 6)]

print(quadrados)
```

**Saída esperada:**

```text
[1, 4, 9, 16, 25]
```

A estrutura básica de uma compreensão de listas pode ser representada da seguinte maneira:

```text
[expressão for elemento in sequência]
```

| Componente | Responsabilidade |
|---|---|
| `expressão` | Define o valor que será armazenado. |
| `elemento` | Representa o item da iteração atual. |
| `sequência` | Fornece os elementos que serão percorridos. |

No exemplo anterior, `numero ** 2` representa a expressão aplicada a cada número gerado por `range(1, 6)`.

### 7.3 Aplicando condições

Também podemos utilizar estruturas condicionais dentro de uma compreensão de listas para selecionar apenas os elementos que atendem a determinado critério.

```python
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Seleciona somente os números pares
pares = [numero for numero in numeros if numero % 2 == 0]

print(pares)
```

**Saída esperada:**

```text
[2, 4, 6, 8, 10]
```

Nesse exemplo, o operador `%` calcula o resto da divisão. Quando o resto da divisão por dois é igual a zero, o número é par.

### 7.4 Aplicação prática: filtrando notas

Considere um sistema acadêmico em que a nota mínima para aprovação seja 7,0.

Podemos utilizar uma compreensão de listas para selecionar apenas as notas que atingiram esse critério.

```python
notas = [8, 6, 9, 5, 7]

# Seleciona as notas iguais ou superiores a 7
aprovadas = [nota for nota in notas if nota >= 7]

print("Notas originais:", notas)
print("Notas aprovadas:", aprovadas)
```

**Saída esperada:**

```text
Notas originais: [8, 6, 9, 5, 7]
Notas aprovadas: [8, 9, 7]
```

A lista original permanece inalterada, enquanto uma nova lista é criada com os valores selecionados.

### 7.5 Criando matrizes com List Comprehension

Também podemos utilizar esse recurso para inicializar matrizes.

```python
# Cria uma matriz 3 x 3 preenchida com zeros
matriz = [[0] * 3 for _ in range(3)]

# Modifica o elemento central
matriz[1][1] = 5

# Exibe a matriz
for linha in matriz:
    print(linha)
```

**Saída esperada:**

```text
[0, 0, 0]
[0, 5, 0]
[0, 0, 0]
```

O caractere `_` é utilizado por convenção quando o valor da variável de iteração não será necessário.

Nesse exemplo, uma nova lista interna é criada a cada repetição, garantindo que as linhas sejam independentes.

> [!WARNING]
> Evite inicializar uma matriz utilizando `[[0] * 3] * 3` quando precisar de linhas independentes. Essa operação repete referências para a mesma lista interna, fazendo com que alterações em uma linha afetem as demais.

### 7.6 Quando utilizar List Comprehension?

A compreensão de listas é recomendada principalmente para operações simples de transformação e filtragem.

| Situação | Estrutura recomendada |
|---|---|
| Transformar elementos de uma lista | List Comprehension |
| Filtrar valores por uma condição simples | List Comprehension |
| Inicializar uma matriz simples | List Comprehension |
| Executar diversas operações por elemento | Laço `for` |
| Trabalhar com condições complexas | Laço `for` |

> [!TIP]
> Priorize a legibilidade do código. Uma compreensão de listas é vantajosa quando facilita a leitura e a compreensão da operação realizada.

---

## 8. Principais Aprendizados (Key Takeaways)

Ao longo deste material, exploramos como Python permite armazenar, acessar, modificar e organizar conjuntos de informações utilizando listas e matrizes.

Os principais conceitos apresentados foram:

| Conceito | Principal aprendizado |
|---|---|
| Listas | Estruturas ordenadas, mutáveis e de tamanho dinâmico. |
| `len()` | Permite consultar a quantidade de elementos. |
| Indexação | Permite acessar posições específicas de uma sequência. |
| Índices negativos | Permitem acessar elementos a partir do final. |
| Fatiamento | Permite selecionar intervalos de uma lista. |
| Métodos nativos | Facilitam operações de inserção, remoção, busca e ordenação. |
| Mutabilidade | Permite modificar o conteúdo de um objeto existente. |
| Referências | Diferentes variáveis podem acessar o mesmo objeto. |
| Cópia superficial | Cria uma nova estrutura externa, preservando referências internas. |
| Matrizes | Organizam informações em linhas e colunas. |
| Laços aninhados | Permitem percorrer estruturas multidimensionais. |
| List Comprehension | Permite criar listas utilizando expressões compactas. |

### Checklist de aprendizagem

Utilize a lista abaixo para acompanhar sua evolução.

- [ ] Consigo criar uma lista e consultar seu tamanho.
- [ ] Compreendo a indexação positiva e negativa.
- [ ] Sei identificar e evitar erros de acesso fora dos limites.
- [ ] Consigo selecionar elementos utilizando fatiamento.
- [ ] Sei adicionar, remover e localizar elementos.
- [ ] Compreendo a diferença entre `sort()` e `sorted()`.
- [ ] Compreendo a diferença entre `b = a` e `b = a.copy()`.
- [ ] Consigo criar e modificar uma matriz 3 × 3.
- [ ] Sei percorrer matrizes utilizando laços aninhados.
- [ ] Consigo utilizar List Comprehension para transformar e filtrar dados.

---

## 9. Materiais de Referência e Leituras Recomendadas

Para aprofundar os conhecimentos apresentados neste material, recomenda-se a consulta aos seguintes recursos:

### Cursos e videoaulas

- [CS50's Introduction to Programming with Python — Harvard University](https://pll.harvard.edu/course/cs50s-introduction-programming-python)
- [Curso de Python — Gustavo Guanabara (Curso em Vídeo)](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6)

### Documentação oficial

- [Python — Estruturas de Dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html)
- [Python — Tipos de Sequências](https://docs.python.org/pt-br/3/library/stdtypes.html#sequence-types-list-tuple-range)
- [Python — Cópias Rasas e Profundas](https://docs.python.org/pt-br/3/library/copy.html)
- [Python — Funções Embutidas](https://docs.python.org/pt-br/3/library/functions.html)
- [PEP 8 — Guia de Estilo para Código Python](https://peps.python.org/pep-0008/)

---

📚 [Retornar ao conteúdo conceitual de Vetores, Listas Dinâmicas e Matrizes](../../conceitos/01-introducao/03-vetores-listas-e-matrizes.md)
