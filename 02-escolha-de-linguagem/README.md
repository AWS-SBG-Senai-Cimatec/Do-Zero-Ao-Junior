# Módulo 02: Escolha de uma Linguagem

> [!IMPORTANT]
> **Antes de escrever sua primeira linha de código:** neste módulo, o aprendizado acontece em camadas. Primeiro você entende **o que cada conceito significa** (de forma independente de linguagem) e depois escolhe **uma trilha prática** (**Python** ou **Java**) para aplicar esse conhecimento no código.

---

## 🎯 Contextualização

Ao sair da lógica pura e dar o primeiro passo para programar em uma linguagem real, é comum tentar decorar regras de sintaxe sem compreender o significado por trás delas. Para evitar esse problema — e para não repetir teoria básica em trilhas diferentes — o **Módulo 02** separa **conceito** de **implementação**.

Aqui você encontra:
1. Uma **base conceitual única** em linguagem natural, com analogias do cotidiano e fluxogramas visuais.
2. **Duas trilhas paralelas** (**Python** e **Java**) para você escolher aquela com a qual mais se identifica.
3. **Exercícios práticos** para consolidar cada etapa antes de avançar.

---

## 💡 Analogia Didática: Regras de Trânsito vs. Escolha do Veículo

Imagine que você quer aprender a viajar de carro ou de moto pela cidade:

* **Os conceitos (`conceitos/`) são como as regras de trânsito:** saber o que é um semáforo, uma rotatória, uma placa de pare ou a faixa de pedestres funciona exatamente do mesmo jeito, independentemente do veículo que você dirige.
* **A linguagem (`python/` ou `java/`) é o veículo que você escolhe para a jornada:**
  * **Python** lembra um **carro automático compacto** — você entra, gira a chave e já sai dirigindo com poucos comandos, ótimo para ganhar velocidade logo no início.
  * **Java** lembra um **caminhão ou carro de câmbio manual com painel completo** — exige um pouco mais de preparação antes de dar a partida e pede atenção explícita a cada detalhe, mas oferece controle rigoroso e estrutura sólida para cargas pesadas e viagens longas.

Ambos levam você ao mesmo destino (construir software de qualidade). O mais importante é escolher aquele que faz mais sentido para o seu momento e seguir a trilha com consistência.

---

## 🏗️ Arquitetura do Módulo

O diretório `02-escolha-de-linguagem/` é organizado em **4 pilares**, cada um dividido por etapas progressivas de aprendizado:

| Pilar | Diretório | Papel no Módulo |
| :--- | :--- | :--- |
| **1. Conceitos** | [`conceitos/`](./conceitos/01-introducao/) | Teoria pura e agnóstica de linguagem, explicada com analogias e diagramas. |
| **2. Trilha Python** | [`python/`](./python/README.md) | Aplicação prática dos conceitos usando Python. |
| **3. Trilha Java** | [`java/`](./java/README.md) | Aplicação prática dos conceitos usando Java. |
| **4. Exercícios** | [`exercicios/`](./exercicios/01-introducao/) | Desafios práticos com resoluções comentadas em Python e Java. |

### Fluxo de Navegação e Progressão por Etapas

```mermaid
flowchart TD
    Start["Módulo 02: Escolha de uma Linguagem"] --> Conceitos["1. Pilar Conceitos<br/>(conceitos/01-introducao/)"]
    Conceitos --> Escolha{"2. Escolha sua Trilha<br/>(Com qual você se identifica mais?)"}

    Escolha -->|"Sintaxe enxuta, dados,<br/>automação e prototipagem"| Python["Trilha Python<br/>(python/01-introducao/)"]
    Escolha -->|"Tipagem explícita, sistemas<br/>corporativos e estrutura rígida"| Java["Trilha Java<br/>(java/01-introducao/)"]

    Python --> ExPy["Prática em Python<br/>(exercicios/01-introducao/python/)"]
    Java --> ExJava["Prática em Java<br/>(exercicios/01-introducao/java/)"]

    ExPy --> Roadmap["Etapa 01 Concluída"]
    ExJava --> Roadmap
```

### Visão Geral das Etapas do Módulo

Atualmente, apenas a etapa **`01-introducao/`** está ativa com materiais disponíveis. As etapas seguintes representam a progressão futura do módulo (ainda sem pastas ou arquivos criados):

```mermaid
flowchart LR
    E1["01-introducao/<br/>(Ativa - Aprender o Básico)"] --> E2["02-poo/<br/>(Em breve - POO)"]
    E2 --> E3["03-classes-utilitarias/<br/>(Em breve - Classes Utilitárias)"]
    E3 --> E4["04-colecoes/<br/>(Em breve - Coleções)"]
    E4 --> E5["05-algoritmos-e-estruturas-de-dados/<br/>(Em breve - AED)"]
```

| Etapa | Pasta | Status | Foco Principal |
| :--- | :--- | :--- | :--- |
| **Etapa 01** | `01-introducao/` | Disponível | Fundamentos: variáveis, tipos, operadores, condicionais, laços, vetores/listas e matrizes. |
| **Etapa 02** | `02-poo/` | Em breve *(visão geral)* | Programação Orientada a Objetos (classes, objetos, encapsulamento, herança e polimorfismo). |
| **Etapa 03** | `03-classes-utilitarias/` | Em breve *(visão geral)* | Manipulação de textos, datas, números, arquivos e recursos padrão da linguagem. |
| **Etapa 04** | `04-colecoes/` | Em breve *(visão geral)* | Listas, conjuntos, mapas/dicionários e manipulação eficiente de coleções de dados. |
| **Etapa 05** | `05-algoritmos-e-estruturas-de-dados/` | Em breve *(visão geral)* | Algoritmos clássicos e Estruturas de Dados (AED). |

---

## ⚖️ Como Escolher sua Linguagem: Python ou Java?

Você **não precisa** dominar as duas linguagens ao mesmo tempo nesta etapa. O objetivo é escolher **a trilha com a qual você mais se identifica** com base nos seus objetivos e na forma como prefere aprender.

### Tabela Comparativa Introdutória

| Critério | Python | Java |
| :--- | :--- | :--- |
| **Legibilidade e Sintaxe Inicial** | Mais direta e enxuta; aproxima-se da leitura em inglês. | Mais verbosa e explícita; exige estrutura formal desde o início. |
| **Curva de Aprendizado Inicial** | Mais suave para escrever os primeiros programas rapidamente. | Um pouco mais íngreme no começo, pois expõe mais conceitos estruturais logo cedo. |
| **Sistema de Tipagem** | **Dinâmica e forte:** você não precisa declarar o tipo da variável manualmente ao criá-la. | **Estática e forte:** você declara explicitamente o tipo de cada dado antes de usá-lo. |
| **Modelo de Execução** | Interpretada (via bytecode no CPython); foco em agilidade de execução e teste. | Compilada para bytecode e executada na JVM; foco em portabilidade e previsibilidade. |
| **Descoberta de Erros** | Muitos erros de tipo aparecem apenas quando aquela linha é executada. | Boa parte dos erros de tipo e contrato é detectada antes mesmo de o programa rodar (na compilação). |
| **Principais Áreas de Mercado** | Ciência de Dados, Inteligência Artificial, Automação, Scripting e Back-end Web. | Sistemas Corporativos de grande porte, Back-end robusto, APIs financeiras e Android. |
| **Ideal para quem...** | Prefere ver resultados rápidos, explorar lógica sem muita cerimônia e focar em dados/automação. | Gosta de regras bem definidas, organização rigorosa de código e quer base forte para engenharia corporativa. |

### Fluxo Rápido de Decisão

```mermaid
flowchart TD
    Q1{"O que mais chama sua atenção<br/>no início da jornada?"}
    Q1 -->|"Escrever código rápido com menos<br/>regras iniciais de estrutura"| R1["Foco em agilidade e legibilidade"]
    Q1 -->|"Entender tipos, contratos e estrutura<br/>rígida desde o primeiro dia"| R2["Foco em robustez e previsibilidade"]

    R1 --> Q2{"Interesse em Dados, IA,<br/>Automação ou Web ágil?"}
    Q2 -->|"Sim"| PickPy["Escolha a Trilha Python"]
    Q2 -->|"Não tenho certeza"| PickPy

    R2 --> Q3{"Interesse em Back-end corporativo,<br/>sistemas grandes ou Mobile Android?"}
    Q3 -->|"Sim"| PickJava["Escolha a Trilha Java"]
    Q3 -->|"Não tenho certeza"| PickJava
```

> [!TIP]
> **Ficou em dúvida?** Não existe escolha errada. Tudo o que você aprender em lógica e fundamentos na etapa `01-introducao/` é transferível para a outra linguagem no futuro.

---

## 🗺️ Mapa Completo de Leitura — Etapa `01-introducao/`

Siga a ordem sugerida abaixo: **leia primeiro o artigo conceitual**, depois acesse **a aula equivalente na trilha escolhida** (**Python** ou **Java**) e finalize **praticando nos exercícios**.

### 1. Base Conceitual (`conceitos/01-introducao/`)

| Ordem | Arquivo | O que você vai aprender |
| :---: | :--- | :--- |
| 01 | [01-tipos-primitivos-e-operadores.md](./conceitos/01-introducao/01-tipos-primitivos-e-operadores.md) | O que é sintaxe, variáveis, tipagem estática vs. dinâmica, tipos primitivos, conversão de tipos (casting) e operadores aritméticos, relacionais e lógicos. |
| 02 | [02-estruturas-condicionais-e-repeticao.md](./conceitos/01-introducao/02-estruturas-condicionais-e-repeticao.md) | Como um programa toma decisões (condicionais) e executa tarefas repetitivas (laços de repetição). |
| 03 | [03-vetores-listas-e-matrizes.md](./conceitos/01-introducao/03-vetores-listas-e-matrizes.md) | Como armazenar múltiplos valores em sequência (vetores e listas dinâmicas) e em tabelas bidimensionais (matrizes). |

---

### 2. Trilhas Práticas (`python/` e `java/`)

#### 🐍 Trilha Python — [Índice da Trilha](./python/README.md)

| Ordem | Arquivo | Conteúdo da Trilha | Conceito Relacionado |
| :---: | :--- | :--- | :--- |
| 01 | [01-introducao-e-ambiente.md](./python/01-introducao/01-introducao-e-ambiente.md) | O que é Python, CPython/bytecode, para que serve, instalação, configuração do `PATH` e primeiro script. | — |
| 02 | [02-sintaxe-tipos-e-operadores.md](./python/01-introducao/02-sintaxe-tipos-e-operadores.md) | Estrutura do código por indentação, tipagem dinâmica/forte, tipos primitivos, entrada/saída e operadores. | [Conceito 01](./conceitos/01-introducao/01-tipos-primitivos-e-operadores.md) |
| 03 | [03-estruturas-condicionais-e-repeticao.md](./python/01-introducao/03-estruturas-condicionais-e-repeticao.md) | Condicionais (`if`/`elif`/`else`), operador ternário e laços de repetição (`while`, `for` e controle de fluxo). | [Conceito 02](./conceitos/01-introducao/02-estruturas-condicionais-e-repeticao.md) |
| 04 | [04-vetores-e-listas.md](./python/01-introducao/04-vetores-e-listas.md) | Listas dinâmicas, indexação negativa, fatiamento (slicing), métodos nativos e matrizes. | [Conceito 03](./conceitos/01-introducao/03-vetores-listas-e-matrizes.md) |

#### ☕ Trilha Java — [Índice da Trilha](./java/README.md)

| Ordem | Arquivo | Conteúdo da Trilha | Conceito Relacionado |
| :---: | :--- | :--- | :--- |
| 01 | [01-introducao-e-ambiente.md](./java/01-introducao/01-introducao-e-ambiente.md) | O que é Java, JVM/JDK/JRE/bytecode, para que serve, instalação do JDK, `JAVA_HOME`/`PATH` e método `main`. | — |
| 02 | [02-sintaxe-tipos-e-operadores.md](./java/01-introducao/02-sintaxe-tipos-e-operadores.md) | Estrutura com chaves e ponto e vírgula, tipos primitivos, textos (`String`), casting, entrada de dados e operadores. | [Conceito 01](./conceitos/01-introducao/01-tipos-primitivos-e-operadores.md) |
| 03 | [03-estruturas-condicionais-e-repeticao.md](./java/01-introducao/03-estruturas-condicionais-e-repeticao.md) | Condicionais (`if`/`else`, `switch-case`), operador ternário e laços (`while`, `do-while`, `for` clássico e `for-each`). | [Conceito 02](./conceitos/01-introducao/02-estruturas-condicionais-e-repeticao.md) |
| 04 | [04-vetores-arrays-e-colecoes.md](./java/01-introducao/04-vetores-arrays-e-colecoes.md) | Arrays nativos de tamanho fixo, listas dinâmicas (`ArrayList`), classes Wrapper e matrizes multidimensionais. | [Conceito 03](./conceitos/01-introducao/03-vetores-listas-e-matrizes.md) |

---

### 3. Exercícios Práticos (`exercicios/01-introducao/`)

| Trilha | Diretório | Descrição |
| :--- | :--- | :--- |
| 🐍 **Python** | [exercicios/01-introducao/python/](./exercicios/01-introducao/python/) | Resoluções executáveis e comentadas em Python dos 6 exercícios propostos (`ex01` a `ex06.py`). |
| ☕ **Java** | [exercicios/01-introducao/java/](./exercicios/01-introducao/java/) | Resoluções compiláveis e comentadas em Java dos 6 exercícios propostos (`Ex01` a `Ex06.java`). |

---

## 🔑 Key Takeaways

* **Conceito antes de sintaxe:** compreender *o que é* uma variável, uma condição ou um laço em `conceitos/` torna o aprendizado de qualquer linguagem muito mais rápido.
* **4 pilares, 1 jornada:** `conceitos/` explica a teoria, `python/` e `java/` mostram o código na prática e `exercicios/` consolida o aprendizado.
* **Escolha consciente, sem pressão:** opte pela linguagem com a qual você mais se identifica (**Python** pela agilidade e clareza inicial ou **Java** pela estrutura explícita e tipagem estática) e siga a etapa `01-introducao/` até o fim.
* **Base para o que vem depois:** dominar a etapa `01-introducao/` prepara você para as próximas etapas do módulo (`02-poo/`, `03-classes-utilitarias/`, `04-colecoes/` e `05-algoritmos-e-estruturas-de-dados/`).

---

## 📚 Referências e Materiais Base de Estudo

### 🐍 Trilha Python
1. **Harvard CS50's Introduction to Programming with Python (CS50P):**
   * [CS50's Introduction to Programming with Python — Harvard University](https://cs50.harvard.edu/python/)
   * *Nota:* Focar nas Weeks 0 a 4 (*Functions, Variables, Conditionals, Loops, Exceptions, Libraries/Collections*) para absorver o padrão de raciocínio.
2. **Curso em Vídeo — Python 3 (Gustavo Guanabara):**
   * *Curso Python #01 - Seja um Programador — Curso em Vídeo* (Mundos 1, 2 e 3 no YouTube)
   * *Nota:* Excelente didática visual em português para instalação, operadores, condições e listas.
3. **Documentação Oficial e Leitura Complementar:**
   * [Tutorial Oficial do Python 3 (em Português)](https://docs.python.org/pt-br/3/tutorial/)
   * Livro *Pense em Python* (*Think Python*) — Allen B. Downey

### ☕ Trilha Java
1. **Maratona Java virado no Jiraya (DevDojo):**
   * *Maratona Java virado no Jiraya — DevDojo* (aulas 01 a 33 no YouTube)
   * *Nota:* Acompanhar desde as aulas de introdução, JDK, JVM, variáveis de ambiente até arrays multidimensionais.
2. **Curso em Vídeo — Java Básico (Gustavo Guanabara):**
   * *Curso de Java #01 - História do Java — Curso em Vídeo* (YouTube)
   * *Nota:* Foco na história, funcionamento da JVM, operadores, estruturas de controle e vetores.
3. **Documentação Oficial e Leitura Complementar:**
   * [Oracle Java SE Documentation — The Java™ Tutorials](https://docs.oracle.com/javase/tutorial/)
   * [W3Schools Java Tutorial](https://www.w3schools.com/java/)