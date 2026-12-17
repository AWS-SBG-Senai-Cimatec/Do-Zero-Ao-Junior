# 01. git remote — Gerenciando Repositórios Remotos

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Sincronização](./README.md)

## 🎯 O que faz

O `git remote` gerencia as conexões entre o seu repositório local e os repositórios hospedados na nuvem (como GitHub, GitLab ou Bitbucket). Em vez de digitar uma URL longa como `https://github.com/usuario/projeto.git` toda vez que precisar enviar ou baixar código, você associa essa URL a um **apelido curto** — por convenção, o principal se chama **`origin`**.

> 💡 **Analogia — A Caixa Postal Internacional:**
> Imagine que o repositório Git no seu computador é uma **caixa de correio privada** na sua mesa, e o repositório remoto é a **agência de correios central** na nuvem onde outras pessoas podem ler e enviar cartas. O `git remote` é a sua agenda de endereços postais: serve para cadastrar a agência, dar um apelido fácil (`origin`), trocar de endereço quando necessário ou remover um contato antigo.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git remote -v` | Lista todos os remotos cadastrados com suas URLs de `fetch` e `push`. | Para conferir para onde seu projeto está apontando. |
| `git remote add <nome> <url>` | Cria um novo atalho apontando para a URL informada. | Ao conectar um repositório local recém-criado ao GitHub (`origin`) ou adicionar o repo original de um fork (`upstream`). |
| `git remote show <nome>` | Exibe detalhes completos do remoto: URLs, branches rastreadas e status de sincronização. | Para diagnosticar problemas de rastreamento ou ver quais branches existem no servidor. |
| `git remote set-url <nome> <nova-url>` | Atualiza a URL de um remoto já existente. | Quando o repositório mudou de nome/dono ou você migrou de HTTPS para SSH. |
| `git remote rename <antigo> <novo>` | Renomeia o apelido de um remoto existente. | Para padronizar nomes (por exemplo, trocar `github` por `origin`). |
| `git remote remove <nome>` | Remove o atalho do seu repositório local (não apaga nada na nuvem). | Quando você não precisa mais se comunicar com aquele servidor remoto. |

---

## 💻 Exemplos Práticos e Saída Esperada

### 1. Conectar seu repositório local pela primeira vez (`origin`)

```bash
git remote add origin https://github.com/seu-usuario/meu-projeto.git
```

```console
(Sem saída no terminal em caso de sucesso)
```

### 2. Listar os remotos configurados (`-v`)

```bash
git remote -v
```

```console
origin  https://github.com/seu-usuario/meu-projeto.git (fetch)
origin  https://github.com/seu-usuario/meu-projeto.git (push)
```

### 3. Inspecionar detalhes de um remoto (`show`)

```bash
git remote show origin
```

```console
* remote origin
  Fetch URL: https://github.com/seu-usuario/meu-projeto.git
  Push  URL: https://github.com/seu-usuario/meu-projeto.git
  HEAD branch: main
  Remote branches:
    main          tracked
    feature/login tracked
  Local branch configured for 'git pull':
    main merges with remote main
  Local ref configured for 'git push':
    main pushes to main (up to date)
```

### 4. Adicionar o repositório original em um Fork (`upstream`)

Muito comum em projetos *Open Source*: `origin` aponta para o **seu fork** e `upstream` aponta para o **repositório oficial** do projeto.

```bash
git remote add upstream https://github.com/organizacao/projeto-oficial.git
git remote -v
```

```console
origin    https://github.com/seu-usuario/projeto-oficial.git (fetch)
origin    https://github.com/seu-usuario/projeto-oficial.git (push)
upstream  https://github.com/organizacao/projeto-oficial.git (fetch)
upstream  https://github.com/organizacao/projeto-oficial.git (push)
```

### 5. Alterar a URL de um remoto (`set-url`)

Útil ao renomear o repositório no GitHub ou migrar de HTTPS para SSH:

```bash
git remote set-url origin git@github.com:seu-usuario/meu-projeto.git
```

### 6. Renomear ou remover um remoto (`rename` / `remove`)

```bash
# Renomear o apelido "antigo" para "origin"
git remote rename antigo origin

# Remover o atalho "upstream" do seu computador
git remote remove upstream
```

---

## 🗺️ Diagrama Visual

```mermaid
flowchart LR
    LOCAL["Repositório Local (seu PC)"]
    ORIGIN["origin (seu repositório ou fork no GitHub)"]
    UPSTREAM["upstream (repositório oficial do projeto)"]

    LOCAL -- "git push / git pull" --> ORIGIN
    UPSTREAM -- "git fetch upstream" --> LOCAL
    ORIGIN -. "Pull Request" .-> UPSTREAM
```

---

## 🛡️ Boas Práticas e Cuidados

> [!NOTE]
> **HTTPS vs. SSH — qual URL usar?**
> - **HTTPS** (`https://github.com/usuario/repo.git`): mais simples para começar; funciona atrás da maioria dos firewalls corporativos e usa o gerenciador de credenciais (ou *Personal Access Token*).
> - **SSH** (`git@github.com:usuario/repo.git`): usa um par de chaves criptográficas no seu computador; depois de configurado uma vez, você não precisa digitar senha ou token a cada `push`.
>
> Você pode alternar entre os dois formatos a qualquer momento usando `git remote set-url origin <nova-url>`.

> [!TIP]
> Quando você usa [`git clone`](../fluxo-basico/02-git-clone.md), o Git configura automaticamente o remoto `origin` apontando para a URL clonada. Você só precisa usar `git remote add origin` quando inicia o projeto localmente com [`git init`](../fluxo-basico/01-git-init.md).

> [!WARNING]
> O comando `git remote remove <nome>` **não exclui o repositório no GitHub** — ele apenas apaga o atalho local e as referências de rastreamento daquele remoto no seu computador. Ainda assim, confira com `git remote -v` antes de remover para evitar desconectar o remoto errado.

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-remote`](https://git-scm.com/docs/git-remote)
- [Pro Git — Trabalhando com Remotos](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Trabalhando-com-Remotos)
- [Guia: Iniciando seu primeiro repositório](../../guias/guia-01-iniciando-seu-primeiro-repositorio.md)
- [Conceito: Configuração, rastreabilidade e identidade](../../conceitos/04-configuracao-rastreabilidade-e-identidade.md)

---

[⬅️ Anterior: git merge](../ramificacao/03-git-merge.md) | [📚 Índice da Categoria](./README.md) | [Próximo: git fetch ➡️](./02-git-fetch.md)
