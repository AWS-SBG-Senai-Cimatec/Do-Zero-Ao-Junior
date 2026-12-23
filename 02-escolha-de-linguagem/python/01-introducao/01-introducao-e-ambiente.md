# Python (Introdução): Sobre a Linguagem, Funcionamento e Ambiente

## 🌍 Contextualização

Se você está começando a programar, Python é um ótimo primeiro passo: o código é fácil de ler e serve para muita coisa.

A linguagem foi criada por **Guido van Rossum** e lançada em 1991. O nome vem do grupo de humor *Monty Python*, não da cobra.

Sua filosofia está no **The Zen of Python** (PEP 20): prefira o simples, o claro e o legível. Quer ler? Digite `import this` no interpretador.

Com Python dá para criar **sites**, analisar **dados**, trabalhar com **inteligência artificial** e **automatizar** tarefas repetitivas.

## 🍳 Como funciona por baixo dos panos

Imagine uma receita. Você escreve do seu jeito (o arquivo `.py`), ela é reescrita em passos curtos (o **bytecode**) e um cozinheiro segue passo a passo (a **máquina virtual**). Quem cuida de tudo isso é o **CPython**, a versão oficial do Python.

```mermaid
flowchart LR
    A["Código<br/>(.py)"] --> B["Bytecode"]
    B --> C["Máquina virtual<br/>do CPython"]
    C --> D["Resultado"]
    B -. "módulos importados" .-> E["Cache (.pyc)"]
```

## 💾 Instalando o Python 3

**Windows:** baixe o **Python Install Manager** em [python.org/downloads](https://www.python.org/downloads/), abra um novo terminal e rode:

```powershell
# Instala a versão mais recente
py install default
```

Se ele perguntar sobre adicionar ao PATH, aceite.

> [!IMPORTANT]
> Usando o instalador clássico (`.exe`)? Marque **"Add python.exe to PATH"** na primeira tela.

**macOS:** baixe o instalador em [python.org/downloads](https://www.python.org/downloads/) e siga os passos.

**Linux (Ubuntu/Debian):**

```bash
# Instala o Python e o suporte a ambientes virtuais
sudo apt update && sudo apt install python3 python3-venv
```

## 🧭 PATH: ensinando o terminal a achar o Python

O **PATH** é a lista de pastas onde o terminal procura programas. Se a pasta do Python não estiver lá, ele não é encontrado.

**Windows:** pesquise "Editar as variáveis de ambiente para sua conta", abra **Path > Editar > Novo** e adicione:

- Install Manager: `%LocalAppData%\Python\bin`
- Instalador clássico (ex.: 3.14): `%LocalAppData%\Programs\Python\Python314\`

**Linux/macOS:** se precisar, adicione ao `~/.bashrc` ou `~/.zshrc`:

```bash
# Troque pelo caminho da sua instalação
export PATH="/caminho/do/python/bin:$PATH"
```

Agora feche o terminal, abra outro e confira:

```bash
# No Linux e macOS, use python3
python --version
```

Apareceu `Python 3.x.x`? Deu certo! 🎉

## 🛠️ VS Code e primeiro script

Instale o [VS Code](https://code.visualstudio.com/) e, em **Extensões**, a extensão **Python** da Microsoft. Depois, crie o arquivo `hello.py`:

```python
# Mostra uma mensagem na tela
print("Olá, mundo!")
```

E execute no terminal:

```bash
# No Linux e macOS, use python3
python hello.py
```

## 📦 Ambientes virtuais

É uma "caixinha" separada para cada projeto, para os pacotes de um não atrapalharem o outro.

```bash
# Cria o ambiente na pasta .venv
python -m venv .venv
```

## 🔑 Key Takeaways

- Python é simples de ler e muito versátil.
- O CPython transforma o código em bytecode e o executa.
- O PATH permite que o terminal encontre o Python.
- Ambientes virtuais mantêm cada projeto organizado.

## 📚 Referências

- [CS50's Introduction to Programming with Python (Week 0)](https://pll.harvard.edu/course/cs50s-introduction-programming-python)
- [Curso Python #01: Seja um Programador (Curso em Vídeo)](https://www.youtube.com/watch?v=S9uPNppGsGo&list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6)
- [Tutorial oficial: Usando o interpretador](https://docs.python.org/pt-br/3/tutorial/interpreter.html)
