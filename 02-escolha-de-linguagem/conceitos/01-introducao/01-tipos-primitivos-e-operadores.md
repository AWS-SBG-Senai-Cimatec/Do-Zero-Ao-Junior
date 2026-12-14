# 🧱 Tipos Primitivos, Variáveis e Operadores

Antes de escrever a primeira linha de código em qualquer linguagem, todo desenvolvedor precisa dominar os **blocos fundamentais da programação**.

Tentar aprender uma linguagem decorando apenas seus comandos específicos é como tentar escrever um livro em um novo idioma decorando frases prontas e sem entender o que é um verbo, um substantivo ou uma regra de pontuação.

Quando você compreende como o computador guarda informações na memória e como ele realiza cálculos e comparações, aprender qualquer linguagem do mercado se torna apenas uma questão de adaptar o vocabulário.

---

## 📝 1. O que é Sintaxe?

Em língua portuguesa, a **gramática** define a ordem correta das palavras e o uso da pontuação para que uma frase faça sentido. De maneira similar, na computação chamamos esse conjunto de regras de **sintaxe**.

A sintaxe determina exatamente como você deve escrever as instruções para que o compilador ou interpretador consiga traduzi-las para código de máquina:
-  Onde abrir e fechar parênteses ou chaves;
-  Como indicar o fim de uma instrução (com quebra de linha, indentação ou ponto e vírgula);
-  Quais palavras são reservadas pela própria linguagem e não podem ser usadas como nomes comuns.

> [!WARNING]
> **Erro de Sintaxe (*Syntax Error*):** Diferente de um ser humano, que entende uma frase mesmo com um erro de digitação, o computador é rigoroso. Se você esquecer um símbolo obrigatório ou quebrar uma regra estrutural da linguagem, o programa sequer será executado.

---

## 📦 2. Variáveis e Constantes

Todo programa existe para receber dados, processá-los e devolver um resultado. Para que esses dados não se percam durante a execução, o programa precisa guardá-los temporariamente na **memória RAM** do computador.

### 🏷️ A analogia das caixas etiquetadas
Imagine a memória RAM como um armário cheio de compartimentos vazios. Para organizar seus dados nesse armário, você usa **caixas etiquetadas**:

- **🔓 Variável:** É uma caixa com uma etiqueta (o nome da variável) onde você guarda um valor que **pode mudar** ao longo da execução do programa. Exemplo: a pontuação de um jogador (`pontuacao = 0` e depois `pontuacao = 150`).
- **🔒 Constante:** É uma caixa com uma etiqueta que recebe um **cadeado de segurança** assim que é criada. O valor guardado ali **não pode ser alterado** enquanto o programa roda. Exemplo: o valor matemático de Pi (`PI = 3.14159`).

```mermaid
flowchart LR
    subgraph RAM["Memória RAM (Armário)"]
        direction TB
        V["📦 Variável: pontuacao<br/>Valor inicial: 0 ➔ Atualizado: 150<br/>(Permite troca de conteúdo)"]
        C["🔒 Constante: PI<br/>Valor fixo: 3.14159<br/>(Lacrada após criação)"]
    end

    Programa["Execução do Programa"] -->|Lê e altera| V
    Programa -->|Apenas lê| C
```

> [!TIP]
> **Boas práticas de nomenclatura:** Escolha nomes claros e descritivos para suas caixas. Em vez de chamar uma variável de `x` ou `temp`, prefira `idade_usuario` ou `saldo_conta`. Código bom é código fácil de ler pra qualquer um, não só pra quem criou.

---

## 🏷️ 3. Sistemas de Tipagem

Não basta guardar um valor na caixa; o computador precisa saber **qual é a natureza desse dado** (se é um número para fazer contas, um texto para exibir na tela ou uma condição verdadeira/falsa), pois cada tipo ocupa uma quantidade diferente de espaço na memória e aceita operações distintas.

A forma como cada linguagem lida com esses tipos define seu **sistema de tipagem**, dividido em dois eixos principais:

### ⚡ Tipagem Estática vs. Tipagem Dinâmica
- **Tipagem Estática:** Você precisa declarar explicitamente qual é o tipo da caixa antes de guardar qualquer coisa nela, e ela nunca poderá guardar outro tipo de dado. A verificação acontece **antes** de o programa rodar (em tempo de compilação). *Exemplo: Java, C, C++.*
- **Tipagem Dinâmica:** Você não precisa declarar o tipo previamente; a linguagem descobre automaticamente qual é o tipo olhando para o valor que você colocou dentro da caixa. A verificação acontece **enquanto** o programa roda (em tempo de execução). *Exemplo: Python, JavaScript.*

### 💪 Tipagem Forte vs. Tipagem Fraca
- **Tipagem Forte:** A linguagem impede operações ilógicas entre tipos diferentes sem que você converta os dados explicitamente (por exemplo, tentar somar o número `10` com o texto `"5"` gera um erro). *Exemplo: Python e Java.*
- **Tipagem Fraca:** A linguagem tenta "adivinhar" sua intenção e converte os tipos automaticamente por baixo dos panos para evitar parar o programa, o que às vezes gera resultados inesperados (como juntar `10 + "5"` e resultar no texto `"105"`). *Exemplo: JavaScript, PHP.*

### 📊 Em síntese

| Característica | Tipagem Estática | Tipagem Dinâmica | Tipagem Forte | Tipagem Fraca |
| :--- | :--- | :--- | :--- | :--- |
| **Declaração de tipo** | Obrigatória no código | Inferida automaticamente | Rigorosa nas operações | Flexível nas operações |
| **Momento da checagem** | Antes de executar (Compilação) | Durante a execução (Runtime) | Em qualquer operação entre tipos | Tenta converter implicitamente |
| **Vantagem principal** | Detecta erros de tipo cedo | Escrita mais rápida e concisa | Evita bugs silenciosos de conversão | Menos código de conversão |
| **Exemplos de linguagens** | Java, C#, Go, Rust | Python, Ruby, JavaScript | Python, Java, C# | JavaScript, PHP |

> [!NOTE]
> **O mito do "Python não tem tipos":** Um erro muito comum entre iniciantes é achar que linguagens dinâmicas não possuem tipos. Na verdade, **Python possui tipagem dinâmica e forte**: os tipos existem e são rigorosamente respeitados, você apenas não precisa escrevê-los na hora de criar a variável.

---

## 🧬 4. Tipos Primitivos

Os **tipos primitivos** são os blocos de construção mais elementares que uma linguagem oferece para representar informações simples na memória. Praticamente qualquer estrutura complexa (como um cadastro de cliente ou um carrinho de compras) é formada pela combinação desses quatro tipos básicos:

### 🔢 1. Inteiros (*Integer* / `int`)
Representam números exatos, positivos, negativos ou zero, **sem parte fracionária**.
- **Quando usar:** Contagens, quantidades em estoque, idade, ou índices de posição.
- **Exemplos:** `-67`, `0`, `100`, `2026`.

### 🎯 2. Ponto Flutuante ou Reais (*Float* / `double`)
Representam números que possuem **casas decimais** (parte fracionária), separados por ponto (`.`) no padrão internacional da programação.
- **Quando usar:** Preços, notas, temperaturas, coordenadas geográficas e medições científicas.
- **Exemplos:** `3.14`, `-0.5`, `199.90`.

> [!WARNING]
> **A armadilha do `0.1 + 0.2`:** Computadores armazenam números em **base binária (0s e 1s)**, e certas frações decimais simples (como `0.1`) geram dízimas periódicas infinitas em binário. Por isso, na maioria das linguagens, calcular `0.1 + 0.2` resulta em `0.30000000000000004`. Para cálculos financeiros críticos, desenvolvedores usam tipos decimais exatos ou trabalham com valores inteiros em centavos.

### ⚖️ 3. Booleanos (*Boolean* / `bool`)
Representam valores lógicos binários que só admitem dois estados possíveis: **Verdadeiro** (`True`/`true`) ou **Falso** (`False`/`false`). O nome homenageia o matemático George Boole.
- **Quando usar:** Tomada de decisões, controle de fluxo e flags de estado (ex: `usuario_autenticado`, `pagamento_aprovado`, `servidor_ativo`).

### 🔤 4. Caracteres e Cadeias de Texto (*Character* / `char` e `String`)
Representam símbolos textuais escritos entre aspas:
- **Caractere (`char`):** Um único símbolo, letra, número tratado como texto ou pontuação (ex: `'A'`, `'@'`, `'9'`). Em algumas linguagens (como Java), existe um tipo específico para um único caractere.
- **String (`str`):** Uma sequência de caracteres formando palavras, frases ou textos inteiros (ex: `"Hello, World!"`, `"AWS SENAI CIMATEC"`). Em outras linguagens (como Python), não há separação e até um único caractere é tratado como texto.

### 📊 Em síntese

| Tipo Primitivo | O que representa | Exemplos | Uso típico no dia a dia |
| :--- | :--- | :--- | :--- |
| **🔢 Inteiro** | Números sem vírgula | `10`, `-5`, `0` | Idade, quantidade de itens |
| **🎯 Ponto Flutuante** | Números com casas decimais | `1.75`, `99.90` | Altura, peso, métricas |
| **⚖️ Booleano** | Estado lógico (Sim/Não) | `Verdadeiro`, `Falso` | Verificações de acesso e status |
| **🔤 Caractere / Texto** | Letras, palavras e símbolos | `'S'`, `"Python"` | Nomes, e-mails, mensagens |

---

## 🔄 5. Conversão de Tipos (*Casting*)

No dia a dia do desenvolvimento, os dados frequentemente chegam no formato errado. Um exemplo clássico é quando um usuário digita a idade em um formulário web ou terminal: para o computador, tudo que é digitado no teclado chega inicialmente como **texto (`String`)**, mesmo que sejam dígitos como `"25"`. Para fazer cálculos matemáticos com esse valor, precisamos convertê-lo para **inteiro**.

Esse processo de transformar um dado de um tipo para outro é chamado de ***Casting*** (conversão de tipos) e ocorre de duas formas:

### 💧 Casting Implícito (*Widening* — Alargamento)
Acontece automaticamente quando você move um dado de um tipo "menor" para um tipo "maior" que comporta toda a informação sem risco de perda.
- **Analogia:** Despejar a água de um copo dentro de um balde. Nada transborda.
- **Exemplo:** Converter um **Inteiro (`10`)** para **Ponto Flutuante (`10.0`)**.

### 🪣 Casting Explícito (*Narrowing* — Estreitamento)
Acontece quando você força manualmente a conversão de um tipo "maior" ou incompatível para outro, assumindo o risco de perder informações no caminho.
- **Analogia:** Despejar um balde cheio dentro de um copo pequeno. O que não couber será descartado.
- **Exemplo:** Converter um **Ponto Flutuante (`9.85`)** para **Inteiro (`9`)** — a parte decimal `.85` é simplesmente cortada, e não arredondada.

```mermaid
flowchart LR
    subgraph Implicito["Casting Implícito (Seguro)"]
        direction LR
        I1["Inteiro: 10"] -->|Conversão automática| F1["Ponto Flutuante: 10.0"]
    end

    subgraph Explicito["Casting Explícito (Risco de Perda)"]
        direction LR
        F2["Ponto Flutuante: 9.85"] -->|Conversão forçada| I2["Inteiro: 9 (Perdeu .85)"]
    end
```

> [!IMPORTANT]
> **Cuidado com conversões inválidas:** Tentar converter o texto `"123"` para número inteiro funciona perfeitamente, mas tentar converter o texto `"abc"` para número inteiro causará um erro em tempo de execução, pois letras não possuem representação numérica direta.

---

## 🧮 6. Operadores e Precedência

Se as variáveis são as caixas onde guardamos dados, os **operadores** são as ferramentas que usamos para transformar, comparar e combinar esses valores.

### ➕ Operadores Aritméticos (Matemática)
Realizam cálculos numéricos e devolvem um resultado numérico:

| Operador | Operação | Exemplo | Resultado | Observação |
| :---: | :--- | :---: | :---: | :--- |
| `+` | Adição | `10 + 3` | `13` | Soma dois valores |
| `-` | Subtração | `10 - 3` | `7` | Subtrai o segundo do primeiro |
| `*` | Multiplicação | `10 * 3` | `30` | Multiplica dois valores |
| `/` | Divisão | `10 / 4` | `2.5` | Divisão decimal completa |
| `//` ou `div` | Divisão Inteira | `10 // 4` | `2` | Descarta a parte fracionária |
| `%` | Módulo (Resto) | `10 % 3` | `1` | Retorna o que sobra da divisão inteira |
| `**` ou `^` | Exponenciação | `2 ** 3` | `8` | Eleva à potência ($2^3$) |

> [!TIP]
> **Para que serve o operador Módulo (`%`)?** Ele é um dos truques mais úteis da programação. Sempre que você quiser saber se um número é **par**, basta verificar se `numero % 2 == 0` (todo número par dividido por 2 deixa resto zero).

### ⚖️ Operadores Relacionais (Comparação)
Comparam dois valores e devolvem sempre um resultado **Booleano (`Verdadeiro` ou `Falso`)**:

| Operador | Significado | Exemplo | Resultado |
| :---: | :--- | :---: | :---: |
| `==` | Igual a | `5 == 5` | ✅ `Verdadeiro` |
| `!=` | Diferente de | `5 != 3` | ✅ `Verdadeiro` |
| `>` | Maior que | `10 > 20` | ❌ `Falso` |
| `<` | Menor que | `10 < 20` | ✅ `Verdadeiro` |
| `>=` | Maior ou igual a | `18 >= 18` | ✅ `Verdadeiro` |
| `<=` | Menor ou igual a | `15 <= 10` | ❌ `Falso` |

> [!WARNING]
> **Não confunda `=` com `==`:** Em programação, um único sinal de igual (`=`) significa **atribuição** ("guarde esse valor dentro dessa variável"). Dois sinais de igual (`==`) significam **comparação** ("este valor é igual àquele?").

### 🧠 Operadores Lógicos e Tabela-Verdade
Permitem combinar duas ou mais expressões booleanas para tomar decisões complexas (como validar um login: *"o e-mail está correto **E** a senha confere?"*):

- **`E` (`AND` / `&&`):** Só retorna `Verdadeiro` se **ambas** as condições forem verdadeiras.
- **`OU` (`OR` / `||`):** Retorna `Verdadeiro` se **pelo menos uma** das condições for verdadeira.
- **`NÃO` (`NOT` / `!`):** Inverte o valor lógico (`Verdadeiro` vira `Falso` e vice-versa).

| Condição A | Condição B | A `E` B (`AND`) | A `OU` B (`OR`) | `NÃO` A (`NOT`) |
| :---: | :---: | :---: | :---: | :---: |
| `Verdadeiro` | `Verdadeiro` | ✅ **`Verdadeiro`** | ✅ **`Verdadeiro`** | ❌ `Falso` |
| `Verdadeiro` | `Falso` | ❌ `Falso` | ✅ **`Verdadeiro`** | ❌ `Falso` |
| `Falso` | `Verdadeiro` | ❌ `Falso` | ✅ **`Verdadeiro`** | ✅ **`Verdadeiro`** |
| `Falso` | `Falso` | ❌ `Falso` | ❌ `Falso` | ✅ **`Verdadeiro`** |

### 🥇 Ordem de Precedência
Assim como na matemática escolar, o computador não resolve expressões simplesmente da esquerda para a direita; ele segue uma hierarquia rígida de prioridades:

1. **Parênteses `()`** — Sempre resolvidos primeiro (de dentro para fora).
2. **Exponenciação** (`**` / `^`).
3. **Multiplicação, Divisão, Divisão Inteira e Módulo** (`*`, `/`, `//`, `%`).
4. **Adição e Subtração** (`+`, `-`).
5. **Operadores Relacionais** (`==`, `!=`, `>`, `<`, `>=`, `<=`).
6. **Operadores Lógicos** (na ordem: `NÃO` ➔ `E` ➔ `OU`).

> 💡 **Exemplo prático:** Na expressão `2 + 3 * 4`, o computador executa primeiro `3 * 4 = 12` e depois `2 + 12 = 14`. Se você quiser somar antes, precisa forçar a prioridade com parênteses: `(2 + 3) * 4 = 20`.

---

## 💻 Veja na Prática

Agora que você aprendeu a teoria por trás dos tipos de dados, variáveis e operadores, chegou a hora de escolher sua trilha para ver como esses conceitos são escritos em código real!

- 🐍 **[Python na Prática — Sintaxe, Tipos Primitivos e Operadores](../../python/01-introducao/02-sintaxe-tipos-e-operadores.md)**
- ☕ **[Java na Prática — Sintaxe, Tipos Primitivos e Operadores](../../java/01-introducao/02-sintaxe-tipos-e-operadores.md)**

---

## 📌 Resumo (*Key Takeaways*)

- 📝 **Sintaxe** é a gramática da linguagem; quebrar suas regras impede o programa de rodar (*Syntax Error*).
- 📦 **Variáveis** armazenam valores mutáveis na memória RAM, enquanto **constantes** protegem valores fixos contra alterações.
- 🏷️ **Tipagem Estática vs. Dinâmica** define *quando* o tipo é verificado (compilação vs. execução); **Tipagem Forte vs. Fraca** define se a linguagem bloqueia misturas automáticas entre tipos diferentes.
- 🧬 Os **quatro tipos primitivos** essenciais são **Inteiros**, **Ponto Flutuante**, **Booleanos** e **Caracteres/Strings**.
- 🔄 ***Casting*** converte valores entre tipos: o *implícito* é seguro, enquanto o *explícito* pode truncar dados.
- 🧮 **Operadores** seguem uma ordem rigorosa de **precedência** (parênteses primeiro, depois aritméticos, relacionais e lógicos).

---

## 📚 Referências Bibliográficas

- 🎓 **Harvard University — CS50's Introduction to Programming with Python (CS50P):** [cs50.harvard.edu/python](https://cs50.harvard.edu/python/) *(Week 0: Functions, Variables)*
- 📺 **Curso em Vídeo — Curso de Python 3 (Prof. Gustavo Guanabara):** [cursoemvideo.com](https://www.cursoemvideo.com/curso/python-3-mundo-1/) *(Módulo 1: Tipos Primitivos e Operadores Aritméticos)*
- ☕ **DevDojo — Maratona Java Virado no Jiraya:** [youtube.com/@DevDojoBrasil](https://www.youtube.com/@DevDojoBrasil) *(Aulas 10 a 26: Tipos Primitivos e Operadores)*
- 📖 **DOWNEY, Allen B.** *Pense em Python: Pense Como um Cientista da Computação*. Novatec Editora.