# 02. git fetch — Baixando Atualizações sem Mesclar

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Sincronização](./README.md)

## 🎯 O que faz

O `git fetch` baixa todas as novidades do repositório remoto (novos commits, novas branches e tags), mas **não altera nenhum arquivo do seu diretório de trabalho** nem mexe na sua branch local. Ele apenas atualiza as **branches de rastreamento remoto** locais (como `origin/main`), permitindo que você inspecione o que mudou antes de decidir integrar.

> 💡 **Analogia — Olhando pela Janela da Caixa Postal:**
> Imagine que você está esperando correspondências na agência de correios (GitHub). Com o `git fetch`, você vai até lá, **olha pela janela** para ver todas as cartas novas que chegaram, mas **ainda não traz nada para dentro de casa**. A sua mesa de trabalho continua exatamente do jeito que você deixou, intacta e segura.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git fetch origin` | Baixa atualizações de todas as branches do remoto `origin`. | Para checar o que a equipe publicou sem interferir no seu código atual. |
| `git fetch --all` | Baixa atualizações de **todos** os remotos configurados (ex.: `origin` e `upstream`). | Quando você trabalha com forks ou múltiplos servidores remotos. |
| `git fetch --prune` (ou `-p`) | Baixa novidades e remove referências locais de branches já apagadas no remoto. | Para manter a lista de branches (`git branch -a`) limpa e atualizada. |
| `git fetch origin <branch>` | Baixa atualizações apenas de uma branch específica. | Em repositórios muito grandes quando você só precisa de uma branch. |

---

## 💻 Exemplos Práticos e Saída Esperada

### 1. Baixar novidades do `origin`

```bash
git fetch origin
```

```console
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (3/3), done.
remote: Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (3/3), 320 bytes | 320.00 KiB/s, done.
From https://github.com/usuario/seu-repositorio
 * [new branch]      feature/login -> origin/feature/login
   a1b2c3d..e4f5a6b  main          -> origin/main
```

### 2. Baixar atualizações de todos os remotos (`--all`)

```bash
git fetch --all
```

```console
Fetching origin
Fetching upstream
From https://github.com/organizacao/projeto-oficial
   3c4d5e6..7f8a9b0  main -> upstream/main
```

### 3. Limpar referências de branches removidas no remoto (`--prune`)

```bash
git fetch --prune
```

```console
From https://github.com/usuario/seu-repositorio
 - [deleted]         (none)     -> origin/feature-antiga
```

### 4. Inspecionar o que foi baixado antes de mesclar

Depois do `git fetch`, compare a sua branch local (`HEAD` / `main`) com a referência atualizada (`origin/main`):

```bash
# Ver quais commits novos existem em origin/main que ainda não estão na sua branch
git log HEAD..origin/main --oneline
```

```console
e4f5a6b feat(auth): adiciona validacao de token JWT
9b8c7d6 fix(ui): corrige alinhamento do botao de login
```

```bash
# Ver exatamente quais linhas mudaram entre sua main local e a origin/main
git diff main origin/main
```

Quando estiver confortável com as mudanças, basta integrar com `git merge origin/main` ou `git rebase origin/main`.

---

## 🗺️ Diagrama Visual

```mermaid
flowchart LR
    REMOTE["Repositório Remoto (origin: main em e4f5a6b)"]
    TRACK["Referência Remota Local (origin/main atualizada para e4f5a6b)"]
    LOCAL["Branch Local (main continua em a1b2c3d)"]
    WT["Diretório de Trabalho (intacto)"]

    REMOTE -- "1. git fetch origin" --> TRACK
    TRACK -. "2. git log / git diff (inspeção segura)" .-> LOCAL
    LOCAL --- WT
```

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Por que muitos devs experientes preferem `git fetch` a `git pull`?**
> Porque o `git fetch` é **100% seguro e não destrutivo**: ele nunca gera conflitos nem altera seus arquivos em andamento. Você pode rodá-lo a qualquer momento do dia para saber se a branch principal avançou.

> [!NOTE]
> Você pode configurar o Git para sempre fazer `--prune` automaticamente em todo `fetch` ou `pull`:
> ```bash
> git config --global fetch.prune true
> ```

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-fetch`](https://git-scm.com/docs/git-fetch)
- [Pro Git — Trabalhando com Remotos](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Trabalhando-com-Remotos)
- [Comando relacionado: `git log`](../revisao/01-git-log.md)
- [Comando relacionado: `git diff`](../revisao/02-git-diff.md)

---

[⬅️ Anterior: git remote](./01-git-remote.md) | [📚 Índice da Categoria](./README.md) | [Próximo: git pull ➡️](./03-git-pull.md)
