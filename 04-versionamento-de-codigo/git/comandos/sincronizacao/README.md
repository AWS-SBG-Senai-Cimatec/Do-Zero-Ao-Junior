# 🌐 Sincronização com Repositórios Remotos

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › Sincronização

> 💡 **A Analogia Central — A Agência de Correios na Nuvem:**
> Imagine que o repositório Git no seu computador é a **sua caixa de correio privada** sobre a mesa, e o repositório remoto (como GitHub, GitLab ou Bitbucket) é uma **agência de correios central** na nuvem onde toda a equipe troca correspondências.
>
> - Com [`git remote`](./01-git-remote.md), você anota o endereço da agência na sua agenda (dando apelidos como `origin` ou `upstream`).
> - Com [`git fetch`](./02-git-fetch.md), você vai até a agência e **olha pela janela** para ver se chegaram cartas novas, sem mexer na sua mesa.
> - Com [`git pull`](./03-git-pull.md), você busca as cartas e **já cola o conteúdo delas** no seu caderno local.
> - Com [`git push`](./04-git-push.md), você coloca as cartas que escreveu no malote e **envia para o mundo**.

---

## 🗺️ Fluxo Visual de Sincronização

```mermaid
flowchart LR
    WT["Diretório de Trabalho (Working Tree)"]
    LOCAL["Repositório Local (ex: main)"]
    TRACK["Referência Remota Local (ex: origin/main)"]
    REMOTE["Repositório Remoto (ex: GitHub)"]

    REMOTE -- "git fetch (baixa sem mesclar)" --> TRACK
    TRACK -- "git merge / git rebase" --> LOCAL
    REMOTE -. "git pull (fetch + integração)" .-> WT
    LOCAL -- "git push (publica commits)" --> REMOTE
    LOCAL --- WT
```

---

## 📚 Resumo dos Comandos desta Categoria

| # | Comando | O que faz | Altera arquivos locais? |
| :--- | :--- | :--- | :--- |
| **01** | [`git remote`](./01-git-remote.md) | Gerencia os endereços (apelidos e URLs) de repositórios remotos conectados ao seu projeto. | Não |
| **02** | [`git fetch`](./02-git-fetch.md) | Baixa novos commits e branches do remoto para inspeção segura, sem mesclar ao seu trabalho. | Não |
| **03** | [`git pull`](./03-git-pull.md) | Baixa as atualizações do remoto e integra imediatamente na branch atual (`fetch` + `merge`/`rebase`). | Sim |
| **04** | [`git push`](./04-git-push.md) | Envia seus commits locais, branches e tags para o repositório remoto. | Não |

---

> [!TIP]
> **Hábito de Ouro no Trabalho em Equipe:** antes de começar uma tarefa nova ou abrir um Pull Request, sincronize seu repositório com `git fetch` ou `git pull`. Isso reduz drasticamente as chances de conflitos grandes.

---

[⬅️ Anterior: git merge](../ramificacao/03-git-merge.md) | [📚 Comandos de Git](../README.md) | [Próximo: 01. git remote ➡️](./01-git-remote.md)
