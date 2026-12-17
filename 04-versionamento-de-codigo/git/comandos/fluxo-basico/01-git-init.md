# 01. git init — Inicialização de Repositórios Locais

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Fluxo Básico](./README.md)

## 🎯 O que faz

O comando `git init` é o ponto de partida de qualquer projeto criado localmente no Git. Ele transforma uma pasta comum do seu computador em um repositório rastreado, criando a pasta oculta `.git` onde todo o histórico de [commits](./05-git-commit.md), [branches](../ramificacao/README.md) e configurações será armazenado.

> [!NOTE]
> **Na analogia do fotógrafo:** executar `git init` é como montar e inaugurar um estúdio novo — antes de tirar qualquer foto, você prepara o espaço onde o álbum oficial será guardado.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git init [flags] [<diretorio>]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git init` | Inicializa um repositório Git na pasta atual. | Quando você já está dentro da pasta do projeto. |
| `git init <diretorio>` | Cria a pasta informada e a inicializa como repositório Git. | Quando quer criar a pasta e iniciar o Git em um só comando. |
| `-b <nome>` / `--initial-branch=<nome>` | Define o nome da branch inicial padrão. | Para iniciar diretamente com a branch `main` em vez do padrão antigo (`master`). |
| `-q` / `--quiet` | Silencia a saída informativa do comando. | Em scripts de automação onde só erros interessam. |

---

## 💻 Exemplos Práticos e Saída Esperada

```bash
# Inicializa o repositório na pasta atual definindo 'main' como branch principal
git init -b main

# Cria uma nova pasta 'meu-projeto' e já a inicializa como repositório Git
git init -b main meu-projeto
```

**Saída esperada no terminal:**

```console
Initialized empty Git repository in C:/Users/usuario/projetos/meu-projeto/.git/
```

O Git confirma que criou com sucesso a pasta oculta `.git`. A partir desse momento, a pasta passa a ser monitorada pelo versionamento.

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Padronize a branch inicial:** sempre utilize `git init -b main` (ou configure globalmente com `git config --global init.defaultBranch main`) para seguir a convenção moderna de mercado.

> [!IMPORTANT]
> **Navegue antes de inicializar:** sempre entre na pasta exata do projeto (`cd meu-projeto`) antes de rodar `git init`, evitando inicializar o Git acidentalmente na sua pasta de usuário (`~`) ou na Área de Trabalho.

> [!WARNING]
> **Execução de `git init` dentro de um repositório existente:**
> - **Na raiz do repositório:** apenas **reinicializa** configurações padrão sem apagar o histórico de commits.
> - **Dentro de uma subpasta:** cria um repositório aninhado (sub-repositório não vinculado), impedindo o repositório principal de rastrear os arquivos daquela subpasta corretamente.

> [!CAUTION]
> **Como remover uma pasta `.git` criada por engano em uma subpasta:**
> 1. Entre na subpasta onde o comando foi executado incorretamente.
> 2. Apague a pasta oculta `.git` criada ali:
>    - **Windows (PowerShell):**
>      ```powershell
>      Remove-Item -Recurse -Force .git
>      ```
>    - **Linux / macOS / Git Bash:**
>      ```bash
>      rm -rf .git
>      ```
> 3. Volte à raiz do projeto e confirme o estado com `git status`.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-init` (git-scm.com)](https://git-scm.com/docs/git-init)
- [Como o Git Funciona por Baixo dos Panos](../../conceitos/02-como-o-git-funciona-por-baixo-dos-panos.md)
- [Guia 01: Iniciando seu Primeiro Repositório](../../guias/guia-01-iniciando-seu-primeiro-repositorio.md)

---

[⬅️ Anterior: Índice da Categoria](./README.md) | [📚 Índice da Categoria](./README.md) | [Próximo: 02. git clone ➡️](./02-git-clone.md)
