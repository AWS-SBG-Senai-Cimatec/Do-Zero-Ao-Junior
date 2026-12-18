# 📦 Vetores, Listas Dinâmicas e Matrizes

Imagine que você precisa desenvolver um sistema responsável por armazenar as notas de todos os alunos de uma universidade. Agora, imagine que esse mesmo sistema também precisa organizar as turmas, controlar as matrículas e representar os assentos disponíveis em um auditório.

Como organizar tantas informações de maneira eficiente? Criar uma variável individual para cada dado seria uma solução viável?

À medida que os programas se tornam mais complexos, surge a necessidade de utilizar **estruturas de dados**, responsáveis por organizar informações e facilitar sua manipulação.

Neste artigo, vamos conhecer três estruturas fundamentais para o desenvolvimento de software: os **vetores (arrays estáticos)**, as **listas dinâmicas (ArrayLists/Lists)** e as **matrizes (arrays multidimensionais)**.

> [!NOTE]
> O objetivo deste material é compreender o funcionamento dessas estruturas de maneira conceitual e visual. Ao final do artigo, você encontrará os guias práticos para aplicar esses conhecimentos em Python e Java.

---

## 🎯 Objetivos de Aprendizagem

Ao concluir este conteúdo, você será capaz de:

* Compreender as limitações do armazenamento de dados em variáveis individuais.
* Entender o funcionamento dos vetores e sua organização na memória.
* Compreender a indexação base zero e os limites de acesso.
* Diferenciar estruturas de tamanho fixo e dinâmico.
* Identificar as principais operações realizadas em listas dinâmicas.
* Representar informações em matrizes utilizando linhas e colunas.
* Compreender o funcionamento de laços de repetição aninhados.

---

## 💡 Por que utilizar vetores?

Quando começamos a aprender programação, normalmente utilizamos variáveis para armazenar informações como nomes, idades, preços ou notas.

Para uma pequena quantidade de informações, essa abordagem funciona perfeitamente. Entretanto, o que aconteceria se precisássemos armazenar centenas ou milhares de valores relacionados?

Imagine um sistema escolar responsável por registrar as notas de cinco alunos. 🎓

Inicialmente, poderíamos criar uma variável para cada nota:

| Variável | Valor |
| :---: | :---: |
| `nota1` | 8,5 |
| `nota2` | 7,0 |
| `nota3` | 9,5 |
| `nota4` | 6,0 |
| `nota5` | 10,0 |

Agora, imagine que essa turma possui 100 alunos. Seria necessário criar 100 variáveis diferentes para armazenar todas as notas seguindo essa mesma abordagem.

Além disso, realizar operações como calcular a média da turma, identificar a maior nota ou consultar os alunos com desempenho abaixo da média exigiria manipular diversas variáveis individualmente.

### ⚠️ Limitações das variáveis individuais

Conforme a quantidade de dados aumenta, alguns problemas começam a surgir:

* **Organização:** torna-se mais difícil identificar e administrar cada variável.
* **Manutenção:** adicionar novos dados pode exigir alterações em diferentes partes do programa.
* **Repetição de código:** operações semelhantes precisam ser realizadas sobre diversas variáveis.
* **Escalabilidade:** o programa torna-se mais difícil de adaptar ao crescimento da quantidade de informações.
* **Legibilidade:** uma grande quantidade de variáveis relacionadas pode dificultar a compreensão do código.

É nesse cenário que os **vetores** se tornam especialmente úteis.

### 📦 Agrupamento indexado de informações

Um vetor é uma estrutura de dados que permite armazenar uma sequência de elementos, geralmente do mesmo tipo, utilizando um único nome para representar o conjunto.

Cada elemento ocupa uma posição específica, identificada por um número chamado **índice**.

Dessa forma, podemos organizar as mesmas cinco notas em uma única estrutura chamada `notas`:

| Índice | `0` | `1` | `2` | `3` | `4` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Notas** | 8,5 | 7,0 | 9,5 | 6,0 | 10,0 |

Agora, conseguimos acessar cada nota individualmente utilizando seu índice:

* `notas[0]` representa a primeira nota (8,5).
* `notas[1]` representa a segunda nota (7,0).
* `notas[2]` representa a terceira nota (9,5).
* `notas[3]` representa a quarta nota (6,0).
* `notas[4]` representa a quinta nota (10,0).

Essa organização também permite utilizar **laços de repetição** para percorrer os elementos e realizar operações sobre todo o conjunto.

### 🔐 Uma analogia com o cotidiano

Imagine um conjunto de armários numerados em uma academia. Cada armário possui uma identificação própria e pode armazenar determinado objeto.

Para encontrar um objeto, basta conhecer o número do armário em que ele foi guardado.

Um vetor funciona de maneira semelhante:

* 🗄️ O conjunto de armários representa o **vetor**.
* 📦 Cada armário representa uma **posição**.
* 🔢 O número do armário representa o **índice**.
* 🎒 O objeto armazenado representa o **valor do elemento**.

```text
              Conjunto de armários

Índice:      0       1       2       3       4
          ┌───────┬───────┬───────┬───────┬───────┐
Objeto:   │ Bolsa │ Livro │ Chave │ Boné  │ Fone  │
          └───────┴───────┴───────┴───────┴───────┘
                              ▲
                         armarios[2]
```

Se quisermos recuperar a chave, por exemplo, basta acessar a posição de índice `2`.

### 📊 Variáveis individuais vs. Vetores

| Característica | Variáveis individuais | Vetores |
| :--- | :--- | :--- |
| Organização | Informações separadas | Informações agrupadas |
| Identificação | Nome de cada variável | Nome do vetor e índice |
| Percurso dos dados | Referências individuais | Laços de repetição |
| Manutenção | Mais trabalhosa em grandes conjuntos | Operações centralizadas |
| Legibilidade | Pode diminuir com o volume de dados | Facilita a organização de dados relacionados |

> [!TIP]
> Sempre que precisar armazenar diversos valores relacionados e realizar operações semelhantes sobre eles, considere utilizar uma estrutura de dados indexada.

---

## 🗃️ Vetores (Arrays Estáticos)

Agora que compreendemos a importância de agrupar informações, podemos explorar como os vetores são organizados e acessados.

Um **array estático** é uma estrutura de dados de tamanho fixo que armazena uma sequência de elementos em posições indexadas.

Em sua representação tradicional, os elementos possuem o mesmo tipo e ocupam posições consecutivas na memória.

### 🧠 Organização na memória

A memória de um computador pode ser imaginada como um grande conjunto de espaços numerados, responsáveis por armazenar informações utilizadas pelos programas.

Em um array tradicional, os espaços destinados aos elementos são organizados de maneira **contígua**, ou seja, um imediatamente após o outro.

Imagine uma prateleira com cinco espaços reservados para organizar livros. Cada livro ocupa uma posição específica, e todos os espaços estão localizados lado a lado. 📚

```text
             Representação conceitual da memória

Índice:       0       1       2       3       4
           ┌───────┬───────┬───────┬───────┬───────┐
Valor:     │  10   │  20   │  30   │  40   │  50   │
           └───────┴───────┴───────┴───────┴───────┘
Endereço:    1000    1004    1008    1012    1016
```

Nesse exemplo ilustrativo, cada elemento ocupa quatro bytes, fazendo com que o endereço do próximo elemento esteja quatro bytes à frente do anterior.

Essa organização permite calcular diretamente a localização de um elemento a partir de seu índice, sem precisar percorrer todos os elementos anteriores.

> [!NOTE]
> Os endereços apresentados são fictícios e possuem finalidade didática. A representação física dos dados pode variar conforme a linguagem, o tipo de elemento e a implementação utilizada.

### 📏 Tamanho fixo

Uma das principais características dos arrays estáticos é que seu tamanho é definido no momento da criação e permanece o mesmo durante a existência daquela estrutura.

Imagine um estacionamento com cinco vagas disponíveis. 🚗

```text
Estacionamento com capacidade para 5 veículos

┌───────┬───────┬───────┬───────┬───────┐
│ Carro │ Carro │ Carro │ Livre │ Livre │
└───────┴───────┴───────┴───────┴───────┘
    0       1       2       3       4
```

Mesmo que apenas três vagas estejam ocupadas, o estacionamento continua possuindo cinco vagas.

Quando todas estiverem ocupadas, será necessário disponibilizar uma nova estrutura com maior capacidade para acomodar outros veículos.

O mesmo princípio se aplica aos arrays de tamanho fixo:

* O tamanho é definido durante a criação.
* Os valores armazenados podem ser modificados.
* A quantidade de posições permanece constante.
* Para aumentar o tamanho, é necessário criar outro array e transferir os elementos existentes.

> [!IMPORTANT]
> Tamanho fixo não significa que os valores armazenados sejam imutáveis. Podemos substituir o conteúdo de uma posição sem alterar o tamanho do vetor.

### 🔢 Indexação base zero

Em linguagens como Python e Java, a contagem dos índices começa em `0`.

Esse comportamento é conhecido como **indexação base zero** (*zero-based indexing*).

Considere um vetor contendo cinco elementos:

| Posição | Primeira | Segunda | Terceira | Quarta | Quinta |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Índice** | `0` | `1` | `2` | `3` | `4` |
| **Valor** | 10 | 20 | 30 | 40 | 50 |

É importante compreender a diferença entre a **quantidade de elementos** e o **índice do último elemento**.

Em um vetor de tamanho `n`, temos:

* **Primeiro índice:** `0`.
* **Último índice:** `n - 1`.
* **Quantidade de elementos:** `n`.

Por exemplo, em um vetor com 100 elementos, os índices não negativos válidos vão de `0` até `99`.

### 🚧 Acesso fora dos limites (Out of Bounds)

Um dos erros mais comuns entre iniciantes ocorre ao tentar acessar uma posição inexistente em um vetor.

Considere novamente um vetor com cinco posições:

```text
Índices:     0       1       2       3       4       5
          ┌───────┬───────┬───────┬───────┬───────┐
Valores:  │  10   │  20   │  30   │  40   │  50   │   X
          └───────┴───────┴───────┴───────┴───────┘
                                                     ▲
                                              Fora dos limites
```

Observe os seguintes acessos:

| Operação | Resultado | Situação |
| :--- | :---: | :---: |
| `vetor[0]` | 10 | ✅ Válido |
| `vetor[2]` | 30 | ✅ Válido |
| `vetor[4]` | 50 | ✅ Válido |
| `vetor[5]` | Posição inexistente | ❌ Inválido |
| `vetor[10]` | Posição inexistente | ❌ Inválido |

Esse tipo de acesso é conhecido como **Out of Bounds**, expressão utilizada para indicar que uma posição está fora dos limites da estrutura.

Dependendo da linguagem utilizada, esse comportamento pode gerar diferentes tipos de exceção:

* 🐍 **Python:** `IndexError`.
* ☕ **Java:** `ArrayIndexOutOfBoundsException`, no caso de arrays.

> [!WARNING]
> Antes de acessar uma posição, verifique se o índice está dentro dos limites da estrutura. Para índices não negativos, a condição geral de acesso válido é `0 <= índice < tamanho`.

### ⚙️ Vantagens e limitações dos arrays estáticos

| Vantagens | Limitações |
| :--- | :--- |
| Acesso direto aos elementos pelo índice | Tamanho fixo |
| Organização contígua na representação tradicional | Necessidade de prever a capacidade |
| Facilidade de percorrer os elementos | Possibilidade de posições não utilizadas |
| Estrutura simples e previsível | Inserções intermediárias podem exigir deslocamentos |

Os arrays estáticos são especialmente úteis quando conhecemos antecipadamente a quantidade de posições necessárias.

Alguns exemplos são os meses do ano, os dias da semana e as casas de um tabuleiro de xadrez.

Mas o que acontece quando não sabemos quantos elementos precisaremos armazenar?

---

## 📋 Listas Dinâmicas (ArrayLists / Lists)

Imagine que você está desenvolvendo um aplicativo de lista de compras. Inicialmente, o usuário adiciona apenas três produtos, mas, ao longo do dia, pode adicionar novos itens ou remover aqueles que já foram comprados. 🛒

Nesse cenário, determinar antecipadamente a quantidade exata de produtos seria difícil.

É aí que entram as **listas dinâmicas**, estruturas que permitem aumentar ou diminuir a quantidade de elementos durante a execução de um programa.

Entre os exemplos mais conhecidos, temos:

* 🐍 **Python:** `list`.
* ☕ **Java:** `ArrayList`, uma implementação da interface `List`.

Essas estruturas permitem trabalhar com conjuntos de informações cujo tamanho pode variar conforme a necessidade da aplicação.

### 📈 Como funciona o redimensionamento?

Listas dinâmicas baseadas em arrays utilizam internamente uma estrutura de armazenamento com determinada capacidade.

Quando novos elementos são adicionados e não existe mais espaço disponível, a implementação pode reservar uma nova área de memória com maior capacidade e transferir os elementos existentes.

Esse processo é chamado de **redimensionamento** (*resizing*).

Considere uma lista inicialmente preenchida com três elementos:

```text
Estado inicial

┌───────┬───────┬───────┐
│  10   │  20   │  30   │
└───────┴───────┴───────┘

Tamanho: 3
Capacidade: 3
```

Agora, imagine que precisamos adicionar o valor `40`.

Como não existem posições disponíveis, a estrutura interna precisa disponibilizar mais espaço.

```text
Após o redimensionamento e a inserção

┌───────┬───────┬───────┬───────┬───────┬───────┐
│  10   │  20   │  30   │  40   │ Livre │ Livre │
└───────┴───────┴───────┴───────┴───────┴───────┘

Tamanho: 4
Capacidade: 6
```

Agora, a lista possui espaço disponível para receber novos elementos sem precisar realizar imediatamente outro redimensionamento.

> [!NOTE]
> O crescimento de três para seis posições é apenas um exemplo ilustrativo. A estratégia de expansão depende da implementação utilizada por cada linguagem.

### 📐 Diferença entre tamanho e capacidade

Para compreender o funcionamento das listas dinâmicas, é importante distinguir dois conceitos:

* **Tamanho (*size*):** quantidade de elementos efetivamente armazenados na lista.
* **Capacidade (*capacity*):** quantidade de posições disponíveis na estrutura interna antes que seja necessário expandi-la.

Imagine uma mochila com espaço para dez livros, mas que atualmente contém apenas quatro. 🎒

Nesse exemplo:

| Característica | Quantidade |
| :--- | :---: |
| Capacidade total | 10 |
| Livros armazenados | 4 |
| Espaços disponíveis | 6 |

A mochila representa a estrutura de armazenamento, enquanto os livros representam os elementos presentes na lista.

> [!IMPORTANT]
> A capacidade disponível não determina os índices que podem ser acessados. Mesmo que a estrutura interna tenha espaço para dez elementos, uma lista com quatro elementos possui apenas quatro posições ocupadas e acessíveis por índices não negativos de `0` até `3`.

### ⚙️ Principais operações em listas dinâmicas

As listas dinâmicas disponibilizam operações que facilitam a manipulação dos dados durante a execução de um programa.

Entre as principais, podemos destacar a inserção, remoção, busca e ordenação.

#### ➕ Inserção

A inserção permite adicionar novos elementos ao final ou em uma posição específica da lista.

```text
Lista inicial:

[10] [20] [30] [40]

Inserção do valor 50 ao final:

[10] [20] [30] [40] [50]
```

Também podemos inserir um elemento entre valores existentes.

```text
Lista inicial:

[10] [20] [40] [50]

Inserção do valor 30 no índice 2:

[10] [20] [30] [40] [50]
           ▲
      Novo elemento
```

Nesse caso, os elementos posteriores são deslocados para abrir espaço para o novo valor.

#### ➖ Remoção

A remoção permite excluir elementos da lista utilizando uma posição ou um valor, dependendo da operação disponibilizada pela linguagem.

```text
Antes da remoção:

[10] [20] [30] [40] [50]
           ▲
     Elemento removido

Após a remoção:

[10] [20] [40] [50]
```

Após a remoção do valor `30`, os elementos seguintes são deslocados para ocupar o espaço deixado por ele.

A quantidade de elementos diminui, mas a capacidade interna não precisa diminuir imediatamente.

#### 🔍 Busca

A busca permite verificar se determinado elemento está presente na lista ou identificar sua posição.

Imagine que precisamos localizar o nome de um aluno matriculado em uma turma.

| Índice | `0` | `1` | `2` | `3` |
| :---: | :---: | :---: | :---: | :---: |
| **Aluno** | Bruno | Ana | Pedro | Julia |

Ao buscar pelo nome `Pedro`, encontramos o elemento localizado no índice `2`.

Uma das maneiras mais simples de realizar essa operação é por meio da **busca linear**, na qual os elementos são verificados sequencialmente até que o valor procurado seja encontrado ou a lista termine.

```text
Busca pelo nome Pedro

[Bruno] → [Ana] → [Pedro] → [Julia]
   ✗        ✗        ✓
                 Encontrado
```

#### 🔄 Ordenação

A ordenação permite reorganizar os elementos de acordo com determinado critério, como ordem crescente, decrescente ou alfabética.

```text
Lista original:

[40] [10] [50] [20] [30]

Ordem crescente:

[10] [20] [30] [40] [50]

Ordem decrescente:

[50] [40] [30] [20] [10]
```

Essa operação é bastante utilizada em sistemas de classificação, organização de produtos, rankings e consultas de informações.

### 📊 Resumo das operações

| Operação | Finalidade | Exemplo de aplicação |
| :--- | :--- | :--- |
| Inserção | Adicionar elementos | Cadastrar um novo aluno |
| Remoção | Excluir elementos | Remover um produto do carrinho |
| Busca | Localizar determinado valor | Consultar um usuário |
| Ordenação | Reorganizar os elementos | Classificar notas |
| Atualização | Modificar um valor existente | Corrigir uma informação |
| Acesso | Consultar uma posição | Recuperar uma nota |

### 🛒 Uma analogia com o cotidiano

Podemos comparar uma lista dinâmica a um carrinho de compras de uma loja virtual.

Durante a navegação, o usuário pode:

* Adicionar novos produtos.
* Remover produtos indesejados.
* Consultar os itens armazenados.
* Modificar informações.
* Organizar os produtos por preço ou nome.

A quantidade de produtos varia constantemente durante a utilização do sistema, tornando uma estrutura dinâmica adequada para essa situação.

```mermaid
flowchart TD
    A["Carrinho vazio"] --> B["Adicionar mouse"]
    B --> C["Mouse"]
    C --> D["Adicionar teclado"]
    D --> E["Mouse, Teclado"]
    E --> F["Adicionar monitor"]
    F --> G["Mouse, Teclado, Monitor"]
    G --> H["Remover teclado"]
    H --> I["Mouse, Monitor"]

    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style C fill:#1d4ed8,stroke:#93c5fd,color:#ffffff
    style E fill:#1d4ed8,stroke:#93c5fd,color:#ffffff
    style G fill:#0f766e,stroke:#5eead4,color:#ffffff
    style I fill:#6d28d9,stroke:#c4b5fd,color:#ffffff
```

### ⚖️ Arrays estáticos vs. Listas dinâmicas

Embora ambas as estruturas permitam armazenar e acessar conjuntos de informações por meio de índices, existem diferenças importantes em seu funcionamento.

| Característica | Arrays estáticos | Listas dinâmicas baseadas em arrays |
| :--- | :--- | :--- |
| Tamanho | Fixo | Variável |
| Redimensionamento | Exige a criação de outra estrutura | Gerenciado automaticamente |
| Acesso por índice | Direto | Direto |
| Inserção | Limitada às posições disponíveis | Permite aumentar o tamanho |
| Remoção | Não reduz o tamanho do array | Reduz a quantidade de elementos |
| Capacidade | Definida na criação | Pode aumentar conforme a necessidade |
| Consumo de memória | Previsível para os elementos reservados | Pode incluir capacidade adicional |
| Aplicação | Quantidade conhecida de posições | Quantidade variável de elementos |

### 🤔 Qual estrutura utilizar?

A escolha depende das necessidades do problema que estamos tentando resolver.

| Situação | Estrutura sugerida |
| :--- | :--- |
| Armazenar os 12 meses do ano | Array estático |
| Registrar os sete dias da semana | Array estático |
| Representar as posições de um tabuleiro fixo | Array multidimensional |
| Gerenciar um carrinho de compras | Lista dinâmica |
| Armazenar usuários cadastrados | Lista dinâmica |
| Registrar o histórico de mensagens | Lista dinâmica |
| Organizar uma playlist de músicas | Lista dinâmica |

> [!TIP]
> Antes de escolher uma estrutura de dados, pergunte-se: a quantidade de elementos será conhecida antecipadamente ou poderá variar durante a execução do programa?

---

## 🗂️ Arrays Multidimensionais (Matrizes)

Até aqui, trabalhamos com estruturas que organizam os dados em uma única direção, como uma fila ou uma prateleira, seja em **arrays estáticos** (tamanho fixo) ou em **listas dinâmicas** (que crescem conforme a necessidade).

Porém, no dia a dia da programação, muitos problemas possuem duas ou mais dimensões: uma planilha financeira, um tabuleiro de xadrez, a grade de pixels de uma imagem ou o **mapa de assentos de um auditório**. 🎭

É aí que entram os **arrays multidimensionais**, conhecidos em seu formato bidimensional como **matrizes**.

Conceitualmente, uma matriz pode ser representada como um **vetor de vetores**. Em vez de cada posição do vetor principal guardar um número ou um texto simples, cada posição guarda outro vetor inteiro.

* ➡️ O **vetor externo** organiza as **linhas** (ex.: as fileiras de um auditório).
* ⬇️ Cada **vetor interno** organiza as **colunas** dentro daquela linha (ex.: os assentos de cada fileira).

> [!TIP]
> **Conexão com o que já vimos:** uma matriz pode ser construída tanto como um array de arrays quanto como uma lista de listas, permitindo diferentes estratégias de organização e redimensionamento.

### 📍 Coordenadas `[linha][coluna]`

Para acessar um item específico em uma matriz, precisamos informar duas coordenadas: primeiro o índice da **linha** e, em seguida, o índice da **coluna**, utilizando o formato `[linha][coluna]`.

Assim como nos vetores simples, as matrizes representadas em Python e Java seguem a **indexação base zero** para índices não negativos.

Tanto as linhas quanto as colunas começam em `0` e vão até `tamanho - 1` em cada dimensão.

Em uma matriz `3 x 3`:

* `[0][0]` aponta para o canto superior esquerdo (primeira linha, primeira coluna).
* `[0][2]` aponta para o canto superior direito (primeira linha, última coluna).
* `[1][1]` aponta para o elemento central (segunda linha, segunda coluna).
* `[2][1]` aponta para a última linha, coluna do meio.
* `[2][2]` aponta para o canto inferior direito (última linha, última coluna).

### 🎭 Uma analogia com o mapa de assentos de um auditório

Imagine um pequeno auditório com três fileiras e três assentos em cada uma delas.

Podemos representar a disponibilidade dos assentos utilizando uma matriz, na qual cada posição indica se determinado lugar está livre ou ocupado.

| | Assento `0` | Assento `1` | Assento `2` |
| :--- | :---: | :---: | :---: |
| **Fileira `0`** | 🟢 Livre | 🔴 Ocupado | 🟢 Livre |
| **Fileira `1`** | 🔴 Ocupado | 🟢 Livre | 🔴 Ocupado |
| **Fileira `2`** | 🟢 Livre | 🟢 Livre | 🔴 Ocupado |

Para consultar a disponibilidade de um assento, utilizamos suas coordenadas.

* `auditorio[0][1]` representa um assento ocupado.
* `auditorio[1][1]` representa um assento livre.
* `auditorio[2][2]` representa um assento ocupado.

Caso uma pessoa reserve o assento central, basta atualizar o valor armazenado na posição `[1][1]`.

Essa organização facilita a representação de informações que possuem uma relação espacial entre linhas e colunas.

### 🔄 Percorrendo uma matriz com laços aninhados

Para ler ou preencher todos os elementos de um vetor simples, podemos utilizar um único laço de repetição (`for`).

Já em uma matriz, uma abordagem comum é utilizar **dois laços aninhados**, ou seja, um laço dentro do outro.

1. O **laço externo** escolhe a **linha** atual (`i`).
2. Para cada linha selecionada, o **laço interno** percorre todas as **colunas** (`j`) daquela linha, da esquerda para a direita.
3. Quando o laço interno termina, o laço externo avança para a próxima linha e o processo se repete até o fim da matriz.

Podemos representar esse comportamento utilizando um pseudocódigo:

```text
Para cada linha i de 0 até 2:
    Para cada coluna j de 0 até 2:
        Visitar a posição [i][j]
```

Considere a seguinte matriz:

```text
┌─────┬─────┬─────┐
│  1  │  2  │  3  │
├─────┼─────┼─────┤
│  4  │  5  │  6  │
├─────┼─────┼─────┤
│  7  │  8  │  9  │
└─────┴─────┴─────┘
```

Durante a execução dos laços, os elementos serão visitados na seguinte ordem:

| Iteração do laço externo | Linha percorrida | Elementos visitados |
| :---: | :---: | :---: |
| Primeira | `0` | 1, 2, 3 |
| Segunda | `1` | 4, 5, 6 |
| Terceira | `2` | 7, 8, 9 |

Ao final, todas as nove posições terão sido visitadas.

> [!NOTE]
> A ordem importa. Como o laço interno completa todas as colunas antes de o externo avançar, a leitura acontece de maneira semelhante à leitura de um texto em português: da esquerda para a direita, linha por linha.

---

## 🎨 Diagramas Visuais

### 🔢 Indexação base zero em um vetor simples (`0 .. n-1`)

Em um vetor com `n = 5` elementos, o último índice não negativo válido é `4` (`n - 1`).

O índice funciona como um **deslocamento** (*offset*) a partir do primeiro elemento. O primeiro item está a `0` passos de distância do início.

```text
Tamanho (n) = 5 | Índices válidos: 0 até 4 (n - 1)

Índice:       0       1       2       3       4
           ┌───────┬───────┬───────┬───────┬───────┐
Valor:     │  10   │  20   │  30   │  40   │  50   │
           └───────┴───────┴───────┴───────┴───────┘
              ▲                               ▲
        Primeiro item                   Último item
          (índice 0)                   (índice n - 1)
```

> [!IMPORTANT]
> Tentar acessar o índice `5`, ou seja, `n`, em um vetor de tamanho `5` é um dos erros mais comuns entre iniciantes, pois o último índice não negativo válido é `n - 1`.

### 📈 Redimensionamento de uma lista dinâmica

O diagrama abaixo representa, de maneira simplificada, o processo de inserção de um novo elemento em uma lista dinâmica baseada em arrays.

```mermaid
flowchart TD
    A["Adicionar novo elemento"] --> B{"Existe capacidade disponível?"}
    B -->|Sim| C["Inserir elemento"]
    B -->|Não| D["Reservar maior capacidade"]
    D --> E["Transferir elementos existentes"]
    E --> C
    C --> F["Atualizar tamanho da lista"]

    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style B fill:#1d4ed8,stroke:#93c5fd,color:#ffffff
    style C fill:#0f766e,stroke:#5eead4,color:#ffffff
    style D fill:#6d28d9,stroke:#c4b5fd,color:#ffffff
    style E fill:#6d28d9,stroke:#c4b5fd,color:#ffffff
    style F fill:#0f766e,stroke:#5eead4,color:#ffffff
```

Observe que o redimensionamento ocorre quando a capacidade interna disponível se torna insuficiente para armazenar o novo elemento.

### 📍 Coordenadas `[linha][coluna]` em uma matriz `3 x 3`

Abaixo, observe como cada célula é identificada pelo par `[linha][coluna]` e como os laços aninhados percorrem a grade linha por linha.

| | Coluna `0` | Coluna `1` | Coluna `2` |
| :--- | :---: | :---: | :---: |
| **Linha `0`** | `[0][0]` | `[0][1]` | `[0][2]` |
| **Linha `1`** | `[1][0]` | `[1][1]` | `[1][2]` |
| **Linha `2`** | `[2][0]` | `[2][1]` | `[2][2]` |

```mermaid
flowchart TB
    subgraph M["Matriz 3 x 3 (vetor de vetores)"]
        direction TB
        L0["Linha 0 → [0][0] | [0][1] | [0][2]"]
        L1["Linha 1 → [1][0] | [1][1] | [1][2]"]
        L2["Linha 2 → [2][0] | [2][1] | [2][2]"]

        L0 --> L1
        L1 --> L2
    end

    style M fill:#1e293b,stroke:#64748b,color:#f8fafc
    style L0 fill:#1d4ed8,stroke:#93c5fd,color:#ffffff
    style L1 fill:#0f766e,stroke:#5eead4,color:#ffffff
    style L2 fill:#6d28d9,stroke:#c4b5fd,color:#ffffff
```

### 🧩 Comparação entre estruturas unidimensionais e bidimensionais

| Característica | Vetor | Matriz |
| :--- | :--- | :--- |
| Dimensões | Uma dimensão | Duas dimensões |
| Organização | Sequência linear | Linhas e colunas |
| Índices para acessar um elemento | Um | Dois |
| Forma de acesso | `vetor[i]` | `matriz[i][j]` |
| Percurso convencional | Um laço | Dois laços aninhados |
| Exemplo | Lista de notas | Planilha de notas |

---

## 💻 Veja na Prática

Agora que você compreendeu o funcionamento dos vetores, das listas dinâmicas e das matrizes, escolha sua linguagem e veja como esses conceitos são implementados e manipulados em código real.

* 🐍 [Python: Vetores e Listas](../../python/01-introducao/04-vetores-e-listas.md)
* ☕ [Java: Vetores, Arrays e Coleções](../../java/01-introducao/04-vetores-arrays-e-colecoes.md)

---

## 📌 Key Takeaways

* **Agrupamento de informações:** vetores permitem organizar diversos elementos relacionados em uma única estrutura, reduzindo a necessidade de variáveis individuais.

* **Arrays estáticos:** possuem tamanho fixo definido durante a criação e permitem acessar diretamente os elementos por meio de índices.

* **Memória contígua:** na representação tradicional de um array, os elementos ocupam posições consecutivas na memória.

* **Listas dinâmicas:** permitem adicionar e remover elementos durante a execução do programa, ajustando seu tamanho conforme a necessidade.

* **Tamanho vs. capacidade:** o tamanho representa a quantidade de elementos armazenados, enquanto a capacidade indica o espaço disponível na estrutura interna.

* **Operações fundamentais:** inserção, remoção, busca, atualização e ordenação permitem manipular conjuntos de informações.

* **Indexação base zero:** em um vetor de tamanho `n`, os índices não negativos válidos vão de `0` até `n - 1`. O mesmo princípio se aplica a cada dimensão de uma matriz.

* **Acesso fora dos limites:** tentar acessar uma posição inexistente pode gerar erros de execução, como `IndexError` em Python e `ArrayIndexOutOfBoundsException` em arrays Java.

* **Matrizes são representáveis como vetores de vetores:** são adequadas para representar dados em duas dimensões, como planilhas, tabuleiros ou mapas de assentos.

* **Notação `[linha][coluna]`:** a primeira coordenada seleciona a linha e a segunda seleciona a posição dentro daquela linha.

* **Laços aninhados:** para percorrer todos os itens de uma matriz linha por linha, o laço externo avança pelas linhas enquanto o interno percorre as colunas de cada linha.

---

## 📚 Referências

* [CS50's Introduction to Programming with Python — Harvard University](https://pll.harvard.edu/course/cs50s-introduction-programming-python)
* [Maratona Java Virado no Jiraya — DevDojo (Arrays e Arrays Multidimensionais)](https://www.youtube.com/playlist?list=PL62G310vn6nFIsOCC0H-C2infYgwm8SWW)
* [Curso em Vídeo — Listas e Vetores (Gustavo Guanabara)](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6)
