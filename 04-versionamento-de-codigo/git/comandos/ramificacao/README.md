# 🌿 Ramificação — Gestão de Branches e Mesclagem

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › **Ramificação**

> [!NOTE]
> **Analogia Central — O Livro e as Folhas de Rascunho:** Imagine que você está escrevendo um livro de sucesso com uma equipe de autores. A versão principal do livro (que vai para as livrarias) está revisada e pronta.
>
> Porém, você deseja testar um final alternativo e um novo personagem sem correr o risco de estragar a história original. O que você faz? Tira cópias das páginas para trabalhar em um rascunho separado. No Git, essas linhas paralelas e seguras de rascunho são chamadas de **Branches** (ramos). Elas permitem que você e sua equipe desenvolvam funcionalidades e correções em paralelo sem quebrar o código principal (`main`).

---

## 🗺️ Como Branches Funcionam na Prática

```mermaid
gitGraph
    commit id: "c1: setup"
    commit id: "c2: home"
    branch feat/login
    checkout feat/login
    commit id: "c3: form"
    commit id: "c4: validacao"
    checkout main
    commit id: "c5: ajuste-css"
    merge feat/login id: "c6: merge login"
```

---

## 📚 Comandos desta Categoria

| # | Comando | O que faz | Papel na Analogia |
| :--- | :--- | :--- | :--- |
| 01 | [`git branch`](./01-git-branch.md) | Lista, cria, renomeia e exclui branches | Organizar e criar novas folhas de rascunho |
| 02 | [`git switch` / `git checkout`](./02-git-switch-e-checkout.md) | Alterna o ambiente de trabalho entre branches | Trocar a folha que está sobre a sua mesa |
| 03 | [`git merge`](./03-git-merge.md) | Integra o histórico de uma branch na branch atual | Colar o rascunho aprovado no livro principal |

---

## 🔗 Leituras Relacionadas

- [Branches e Ponteiros (`HEAD`)](../../conceitos/06-branches-e-ponteiros-head.md)
- [Estratégias de Integração: Merge vs. Rebase](../../conceitos/07-estrategias-de-integracao-merge-vs-rebase.md)
- [Guia 02: Fluxo de Trabalho com Feature Branches](../../guias/guia-02-fluxo-de-trabalho-com-feature-branches.md)
- [Guia 03: Resolvendo Conflitos de Merge Passo a Passo](../../guias/guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md)

---

[⬅️ Anterior: Revisão](../revisao/README.md) | [📚 Índice de Comandos](../README.md) | [Começar: 01. git branch ➡️](./01-git-branch.md)
