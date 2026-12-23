# 🐍 Python (Introdução): Sobre a Linguagem, Funcionamento e Ambiente

> Este é o primeiro passo da trilha Python. Antes de escrever qualquer `if` ou `for`, vale entender **o que é o Python**, **como ele roda o seu código por baixo dos panos** e **como deixar o computador pronto** para programar sem dor de cabeça com instalação e `PATH`.

Se você escolheu Python, escolheu bem: é uma das linguagens mais usadas do mundo, tem uma sintaxe que parece quase inglês e serve para muita coisa, de scripts simples que automatizam tarefas chatas até sistemas web e modelos de Inteligência Artificial.

---

## 1. O que é o Python?

### Um pouco de história
O Python foi criado pelo programador holandês **Guido van Rossum** e teve sua primeira versão pública em **1991**. A ideia era ter uma linguagem fácil de ler e de escrever, sem abrir mão do poder para resolver problemas reais.

E não, o nome não vem da cobra 🐍. Guido era fã do grupo de comédia britânico **Monty Python**, e escolheu o nome por ser curto, único e um pouco misterioso. A cobra virou mascote depois.

Hoje a linguagem é mantida pela **Python Software Foundation (PSF)** e por uma comunidade gigante de voluntários. Ela é **open source** e gratuita.

> [!NOTE]
> Existem duas "gerações" de Python: o **Python 2** (descontinuado em 2020) e o **Python 3**, que é o que usamos hoje. Se encontrar algum tutorial antigo com `print "Olá"` (sem parênteses), é Python 2. Pode ignorar.

### A filosofia: The Zen of Python (PEP 20)
O Python tem uma espécie de "manifesto" com 19 princípios que guiam como a linguagem foi pensada e como a comunidade escreve código. Ele está documentado na [PEP 20](https://peps.python.org/pep-0020/) e escondido dentro do próprio Python. Abra o terminal, entre no modo interativo e digite:

```python
>>> import this
```

Alguns princípios que você vai sentir na prática ao longo da trilha:

* **"Bonito é melhor que feio."** Código também é para ser lido por pessoas, não só pela máquina.
* **"Simples é melhor que complexo."** Se existe um jeito direto de resolver, use ele.
* **"Legibilidade conta."** É por isso que o Python usa **indentação** (espaços no começo da linha) para organizar os blocos, em vez de chaves `{ }`.

### Onde o Python é usado?
O Python é uma linguagem de **propósito geral**, ou seja, não foi feita para uma área só. Algumas das principais:

| Área | O que dá para fazer | Ferramentas famosas |
| :--- | :--- | :--- |
| 🌐 **Desenvolvimento Web** | Back-end de sites e APIs | Django, Flask, FastAPI |
| 📊 **Dados e Análise** | Tratar planilhas, gerar gráficos e relatórios | Pandas, Matplotlib |
| 🤖 **Inteligência Artificial** | Machine Learning, visão computacional, LLMs | scikit-learn, PyTorch, TensorFlow |
| ⚙️ **Automação e Scripts** | Renomear arquivos, ler e-mails, preencher planilhas | Biblioteca padrão, Selenium |
| ☁️ **Cloud e DevOps** | Automatizar infraestrutura e serviços na nuvem | boto3 (SDK da AWS), AWS Lambda |

> [!TIP]
> Não precisa se preocupar com essas ferramentas agora. Elas aparecem bem mais pra frente. O importante é saber que **o que você aprender de Python básico aqui serve para todas essas áreas**.

---

## 2. Como o Python funciona por baixo dos panos

Muita gente fala que "Python é uma linguagem interpretada". Isso está certo, mas a história completa é um pouco mais interessante. Quando você roda `python meu_script.py`, acontecem **duas etapas**, sem você perceber:

1. **Compilação para bytecode:** o Python lê o seu arquivo `.py` e traduz o código para uma linguagem intermediária chamada **bytecode**. Ele ainda não é código de máquina (aquele que o processador entende), é uma versão mais "mastigada" do seu código.
2. **Execução pela máquina virtual:** esse bytecode é executado, instrução por instrução, pela **PVM** (*Python Virtual Machine*), que é quem de fato conversa com o sistema operacional e o hardware.

A implementação oficial do Python, a que você baixa no site python.org, se chama **CPython** (porque foi escrita em linguagem C). É ela que faz esse trabalho todo.

### Uma analogia: a receita traduzida
Pensa numa receita escrita em português (o seu `.py`) que vai ser preparada por um cozinheiro que só lê um "dialeto de cozinha" (a PVM).

* Primeiro, alguém **traduz a receita inteira** para o dialeto (bytecode).
* Depois, o cozinheiro **vai lendo e executando** passo a passo.
* Se você não mudar a receita, a tradução fica guardada e da próxima vez já pula essa etapa.

```mermaid
flowchart LR
    A["📄 meu_script.py<br/>(código-fonte)"] -->|compilação| B["📦 bytecode<br/>(.pyc em __pycache__)"]
    B -->|interpretação| C["⚙️ PVM<br/>(máquina virtual do CPython)"]
    C --> D["💻 Sistema Operacional<br/>e Hardware"]
```

### E onde fica esse bytecode?
Quando você **importa** um módulo seu (por exemplo, `import calculos`), o Python salva o bytecode numa pasta chamada `__pycache__`, com arquivos terminados em `.pyc`. Assim, na próxima execução, ele não precisa traduzir tudo de novo se o arquivo não mudou.

```bash
meu-projeto/
├── main.py
├── calculos.py
└── __pycache__/
    └── calculos.cpython-315.pyc   # bytecode gerado automaticamente
```

> [!NOTE]
> O `cpython-315` no nome indica a implementação e a versão do Python que gerou o arquivo (aqui, CPython 3.15). O arquivo principal que você executa direto (`python main.py`) normalmente não ganha um `.pyc` salvo, só os módulos importados.

> [!TIP]
> A pasta `__pycache__` pode ser apagada sem medo, o Python cria de novo quando precisar. E ela **não deve ir para o GitHub**: adicione `__pycache__/` no seu `.gitignore`.

### Curiosidade: dá para ver o bytecode
O módulo `dis` (de *disassembler*) mostra as instruções de bytecode de uma função. Não é algo que você vai usar no dia a dia, mas ajuda a enxergar que essa etapa existe mesmo:

```python
import dis

def soma(a, b):
    return a + b

dis.dis(soma)  # mostra instruções como LOAD_FAST e BINARY_OP
                # (os nomes exatos mudam um pouco de uma versão para outra)
```

> [!IMPORTANT]
> Essa explicação complementa o artigo geral sobre linguagens compiladas e interpretadas do módulo de fundamentos. O Python fica no meio do caminho: **compila para bytecode e interpreta o bytecode**. Isso ajuda a entender por que ele é tão prático de usar, e também por que costuma ser mais lento que linguagens compiladas direto para código de máquina, como C.

---

## 3. Instalando o Python 3

Antes de instalar, confira se você já não tem o Python na máquina. Abra o terminal (PowerShell no Windows, Terminal no Linux/macOS) e rode:

```bash
python --version
# ou, no Linux e no macOS:
python3 --version
```

Se aparecer algo como `Python 3.15.x`, você já está pronto e pode pular para a [seção 5](#5-preparando-o-vs-code-e-rodando-o-primeiro-script). Se der erro ou aparecer uma versão `2.x`, siga o passo a passo do seu sistema.

### 🪟 Windows

Hoje o site oficial recomenda o **Python install manager**, um instalador que gerencia as versões do Python para você.

1. Abra a **Microsoft Store**, procure por **"Python install manager"** e instale. Outra opção é baixar o instalador direto em [python.org/downloads](https://www.python.org/downloads/).
2. Abra um **novo** PowerShell e rode `py install --configure`. Ele faz algumas perguntas de configuração e instala a versão mais recente do Python 3.
3. Quando ele perguntar se pode **adicionar a pasta de comandos ao `PATH`**, responda que sim.
4. Feche e abra o terminal de novo e confira com `python --version`.

> [!IMPORTANT]
> **Usando o instalador tradicional (`.exe`)?** Ele ainda existe no python.org para algumas versões. Nesse caso, na primeira tela do instalador, **marque a caixa "Add python.exe to PATH"** antes de clicar em *Install Now*. Esse é, de longe, o erro mais comum de quem está começando: esquecer essa caixinha e depois o terminal não reconhecer o comando `python`.

### 🐧 Linux (Ubuntu e Debian)

A maioria das distros já vem com o Python 3 instalado, porque o próprio sistema usa ele. Normalmente só falta instalar o `pip` (gerenciador de pacotes) e o suporte a ambientes virtuais:

```bash
# Atualiza a lista de pacotes
sudo apt update

# Instala o Python 3, o pip e o módulo de ambientes virtuais
sudo apt install python3 python3-pip python3-venv

# Confere a versão instalada
python3 --version
```

> [!WARNING]
> No Linux o comando costuma ser `python3`, e não `python`. **Não remova nem substitua o Python do sistema**, porque várias ferramentas do Ubuntu dependem dele. Se você já viu o material de [Linux (Ubuntu e Debian)](../../../01-fundamentos/sistemas-operacionais/), lembra do cuidado com o `sudo`: vale aqui também.

### 🍎 macOS

1. Baixe o instalador para macOS em [python.org/downloads](https://www.python.org/downloads/) e siga o assistente (é o famoso "avançar, avançar, concluir").
2. Se você usa o [Homebrew](https://brew.sh/), também dá para instalar pelo terminal:

```bash
brew install python
```

3. Confira com `python3 --version`.

---

## 4. Entendendo a variável `PATH`

### O que é o `PATH`?
Quando você digita `python` no terminal, o sistema operacional precisa descobrir **onde está o programa** com esse nome. Ele não sai procurando no computador inteiro (ia demorar demais). Em vez disso, ele olha uma lista de pastas guardada numa variável de ambiente chamada **`PATH`**.

Pensa no `PATH` como a **agenda de contatos do terminal**: se a pasta do Python não está na agenda, o terminal simplesmente não sabe para onde "ligar", mesmo que o Python esteja instalado.

```mermaid
flowchart TD
    A["Você digita: python"] --> B{"O SO procura nas pastas do PATH"}
    B -->|"Encontrou python.exe"| C["✅ Python abre"]
    B -->|"Não encontrou em nenhuma"| D["❌ Comando não reconhecido"]
```

### O erro clássico
Se o Python foi instalado mas não entrou no `PATH`, você vai ver algo assim:

```text
# No Windows (PowerShell)
python : O termo 'python' não é reconhecido como nome de cmdlet, função,
arquivo de script ou programa operável.

# No Linux / macOS
bash: python: command not found
```

### Como consultar o `PATH`

```bash
# Windows (PowerShell): mostra uma pasta por linha
$env:Path -split ';'

# Linux / macOS
echo $PATH

# Descobrir de onde o comando está vindo
where.exe python      # Windows
which python3         # Linux / macOS
```

### Configurando o `PATH` manualmente no Windows
Se você esqueceu a caixinha na instalação, não precisa reinstalar. Dá para adicionar na mão:

1. Descubra a pasta onde o Python foi instalado. Com o instalador tradicional, normalmente é algo como `C:\Users\SEU_USUARIO\AppData\Local\Programs\Python\Python315\`.
2. Aperte `Win`, pesquise por **"variáveis de ambiente"** e abra **"Editar as variáveis de ambiente para sua conta"**.
3. Selecione a variável **`Path`** e clique em **Editar**.
4. Clique em **Novo** e adicione duas linhas:
   * `C:\Users\SEU_USUARIO\AppData\Local\Programs\Python\Python315\`
   * `C:\Users\SEU_USUARIO\AppData\Local\Programs\Python\Python315\Scripts\` (é onde ficam o `pip` e outras ferramentas)
5. Clique em **OK** em todas as janelas, **feche e abra o terminal** e teste com `python --version`.

> [!TIP]
> **Digitou `python` e abriu a Microsoft Store?** Isso acontece por causa de um "atalho" do Windows chamado *alias de execução de aplicativo*. Pesquise por **"Aliases de execução do aplicativo"** nas configurações do Windows e desative os itens `python.exe` e `python3.exe`, ou instale o Python pelo install manager, que já cuida disso.

> [!IMPORTANT]
> Toda mudança no `PATH` só vale para terminais **abertos depois** da alteração. Se você mudou e continua dando erro, a primeira coisa a fazer é fechar e abrir o terminal (e o VS Code, se estiver usando o terminal dele).

---

## 5. Preparando o VS Code e rodando o primeiro script

Dá para escrever Python até no Bloco de Notas, mas um bom editor ajuda muito: ele colore o código, aponta erros antes de rodar e sugere nomes enquanto você digita. Aqui vamos usar o **Visual Studio Code**, que é gratuito e o mais usado pela comunidade.

### Instalando a extensão do Python
1. Baixe e instale o VS Code em [code.visualstudio.com](https://code.visualstudio.com/).
2. Abra o VS Code, vá na aba **Extensões** (`Ctrl + Shift + X`) e procure por **"Python"**.
3. Instale a extensão oficial publicada pela **Microsoft**. Ela já traz junto o *Pylance* (que faz o autocompletar e a checagem de erros).
4. Abra a paleta de comandos (`Ctrl + Shift + P`), digite **"Python: Select Interpreter"** e escolha a versão do Python que você instalou.

### O primeiro script: `hello.py`
Crie uma pasta para seus estudos (por exemplo, `estudos-python`), abra ela no VS Code (**Arquivo > Abrir Pasta**) e crie um arquivo chamado `hello.py`:

```python
# hello.py
# Meu primeiro script em Python

nome = input("Qual é o seu nome? ")  # lê um texto digitado no terminal
print(f"Olá, {nome}! Bem-vindo(a) à trilha Python 🐍")  # f-string: insere a variável no texto
```

Agora abra o terminal integrado do VS Code (`Ctrl + '`) e rode:

```bash
python hello.py      # Windows
python3 hello.py     # Linux / macOS
```

Saída esperada:

```text
Qual é o seu nome? Ana
Olá, Ana! Bem-vindo(a) à trilha Python 🐍
```

> [!TIP]
> O botão de ▶️ (*Run Python File*) no canto superior direito do VS Code faz a mesma coisa. Mesmo assim, **acostume-se a rodar pelo terminal**: é assim que você vai executar scripts em servidores, em contêineres e na nuvem.

### Bônus: o modo interativo (REPL)
Se você digitar só `python` (ou `python3`) no terminal, sem nome de arquivo, abre o **modo interativo**, onde cada linha é executada na hora. É ótimo para testar coisas rápidas:

```python
>>> 2 + 3
5
>>> "python".upper()
'PYTHON'
>>> exit()
```

---

## 6. Uma palavra sobre ambientes virtuais (`venv`)

Mais pra frente, nos seus projetos, você vai instalar bibliotecas externas com o `pip`. O problema é que, se tudo for instalado "no Python do computador", um projeto pode precisar da versão 1 de uma biblioteca e outro da versão 2, e aí começa a confusão.

O **ambiente virtual** resolve isso criando uma "caixinha" isolada de Python **para cada projeto**. É como cada projeto ter sua própria mochila com só o que ele precisa.

```bash
# Cria o ambiente virtual na pasta .venv (no Linux/macOS, use python3)
python -m venv .venv

# Ativa o ambiente
.venv\Scripts\activate         # Windows (PowerShell)
source .venv/bin/activate      # Linux / macOS

# Quando terminar, desativa
deactivate
```

Com o ambiente ativado, o terminal mostra `(.venv)` no começo da linha.

> [!TIP]
> Se o PowerShell reclamar que "a execução de scripts foi desabilitada neste sistema", rode uma vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e tente ativar de novo.

> [!NOTE]
> Para os exercícios desta etapa **você não precisa de ambiente virtual**, porque vamos usar só a biblioteca padrão do Python. Fica aqui só para você já saber que existe. Lembre também de colocar `.venv/` no `.gitignore`.

---

## 7. Resumo / Principais Pontos de Atenção (Key Takeaways)

* **Python** é uma linguagem de propósito geral, criada por Guido van Rossum em 1991, com foco em **legibilidade** (veja o *Zen of Python* com `import this`).
* O **CPython** primeiro compila o seu `.py` para **bytecode** e depois executa esse bytecode na **PVM**. Os `.pyc` ficam em `__pycache__` e não vão para o Git.
* No Windows, instale pelo **Python install manager** ou, no instalador tradicional, **marque "Add python.exe to PATH"**. No Linux, o comando é `python3`.
* O **`PATH`** é a lista de pastas onde o terminal procura programas. "Comando não reconhecido" quase sempre é problema de `PATH`.
* Sempre valide a instalação com **`python --version`** (ou `python3 --version`) num terminal novo.
* Use o **VS Code com a extensão oficial do Python** e se acostume a rodar seus scripts pelo terminal.
* **`venv`** isola as dependências de cada projeto. Você vai usar bastante mais pra frente.

---

## 8. Referências e Materiais Recomendados

* [CS50's Introduction to Programming with Python, Harvard University (Week 0)](https://pll.harvard.edu/course/cs50s-introduction-programming-python)
* [Curso Python #01 - Seja um Programador, Curso em Vídeo (Gustavo Guanabara)](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6)
* [Tutorial Oficial do Python 3: Usando o interpretador Python](https://docs.python.org/pt-br/3/tutorial/interpreter.html)
* [PEP 20: The Zen of Python](https://peps.python.org/pep-0020/)
* [Documentação oficial: Usando Python no Windows](https://docs.python.org/pt-br/3/using/windows.html)
* [Documentação oficial: venv, criação de ambientes virtuais](https://docs.python.org/pt-br/3/library/venv.html)

---

[⬅️ Voltar para a Trilha Python](../README.md) · [Próximo: Sintaxe, Tipos e Operadores ➡️](./02-sintaxe-tipos-e-operadores.md)
