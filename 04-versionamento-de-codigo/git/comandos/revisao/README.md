# 🔍 Revisão — Inspeção e Auditoria de Alterações

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › **Revisão**

> [!NOTE]
> **Analogia Central — O Auditor de Documentos:** Imagine que você é um auditor de documentos em um escritório. Antes de aprovar a publicação de um relatório, você precisa folhear o histórico de revisões que sua equipe fez, comparar a versão atual com a versão anterior linha por linha e inspecionar exatamente quem fez cada alteração.
>
> No Git, esse trabalho de auditoria é feito pelos comandos de revisão:
> - O [`git log`](./01-git-log.md) permite folhear o histórico de [commits](../fluxo-basico/05-git-commit.md).
> - O [`git diff`](./02-git-diff.md) compara linha por linha o que mudou entre o diretório de trabalho, a *staging area*, commits ou [branches](../ramificacao/README.md).
> - O [`git show`](./03-git-show.md) examina em detalhes os metadados e o *diff* de um commit específico.

---

## 🗺️ Qual Comando de Revisão Usar?

```mermaid
flowchart TD
    Q{"O que você precisa auditar?"}
    Q -->|"Linha do tempo de vários commits"| LOG["git log<br/>(Histórico geral e filtros)"]
    Q -->|"Diferenças linha a linha entre dois estados"| DIFF["git diff<br/>(Working Dir · Staging · Branches)"]
    Q -->|"Detalhes completos de UM commit específico"| SHOW["git show<br/>(Metadados + diff de um objeto)"]
```

---

## 📚 Comandos desta Categoria

| # | Comando | O que faz | Papel na Analogia |
| :--- | :--- | :--- | :--- |
| 01 | [`git log`](./01-git-log.md) | Exibe a linha do tempo de commits com filtros | Folhear o registro histórico de versões |
| 02 | [`git diff`](./02-git-diff.md) | Compara diferenças linha por linha entre estados | Colocar duas versões lado a lado |
| 03 | [`git show`](./03-git-show.md) | Mostra metadados e alterações de um commit ou tag | Abrir a ficha detalhada de uma revisão |

---

## 🔗 Leituras Relacionadas

- [Anatomia de um Commit e Conventional Commits](../../conceitos/05-anatomia-de-um-commit-e-conventional-commits.md)
- [Zonas e Ciclo de Vida de Arquivos](../../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)

---

[⬅️ Anterior: Fluxo Básico](../fluxo-basico/README.md) | [📚 Índice de Comandos](../README.md) | [Começar: 01. git log ➡️](./01-git-log.md)
