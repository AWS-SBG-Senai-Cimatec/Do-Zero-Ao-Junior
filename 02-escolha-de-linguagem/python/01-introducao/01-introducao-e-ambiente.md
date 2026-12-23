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
```

> [!IMPORTANT]
> Essa explicação complementa o artigo geral sobre linguagens compiladas e interpretadas do módulo de fundamentos. O Python fica no meio do caminho: **compila para bytecode e interpreta o bytecode**. Isso ajuda a entender por que ele é tão prático de usar, e também por que costuma ser mais lento que linguagens compiladas direto para código de máquina, como C.
