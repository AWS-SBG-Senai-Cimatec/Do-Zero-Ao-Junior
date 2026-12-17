# 🛠️ Guias Práticos de Git

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › Guias Práticos

Bem-vindo(a) à coleção de **laboratórios hands-on de Git**! Aqui você coloca a mão na massa em cenários reais do dia a dia de desenvolvimento — desde inicializar o primeiro repositório até resolver conflitos, desfazer erros com segurança, manter o histórico limpo e gerenciar trocas urgentes de contexto.

> [!TIP]
> **Como aproveitar melhor estes guias:** abra o terminal ao lado da leitura e execute cada comando em uma pasta temporária de estudos. Todos os guias são **100% autocontidos e reproduzíveis**.

---

## 🗺️ Progressão Recomendada

```mermaid
flowchart LR
    G1["Guia 01: Primeiro Repositório"] --> G2["Guia 02: Feature Branches"]
    G2 --> G3["Guia 03: Conflitos de Merge"]
    G3 --> G4["Guia 04: Desfazendo Erros"]
    G4 --> G5["Guia 05: Histórico Limpo com Rebase"]
    G5 --> G6["Guia 06: Pausando com Stash"]
    G6 --> GH["Trilha GitHub"]
```

---

## 📚 Índice de Guias

| # | Guia | O que você vai praticar | Nível | Tempo estimado |
| :---: | :--- | :--- | :---: | :---: |
| 01 | [Iniciando seu Primeiro Repositório](./guia-01-iniciando-seu-primeiro-repositorio.md) | `git init -b main`, `git config`, `.gitignore`, `git add`, `git commit` (Conventional Commits) e `git log` | Iniciante | ~15 min |
| 02 | [Fluxo de Trabalho com Feature Branches](./guia-02-fluxo-de-trabalho-com-feature-branches.md) | `git switch -c`, commits atômicos, `git merge` e limpeza com `git branch -d` | Iniciante | ~20 min |
| 03 | [Resolvendo Conflitos de Merge Passo a Passo](./guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md) | Simulação de conflito na `main`, marcadores `<<<<<<<` / `=======` / `>>>>>>>`, VS Code e `git merge --abort` | Iniciante / Intermediário | ~20 min |
| 04 | [Desfazendo Erros e Salvando Seu Dia](./guia-04-desfazendo-erros-e-salvando-seu-dia.md) | `git commit --amend`, `git restore`, `git reset` (`--soft`, `--mixed`, `--hard`), `git revert` e `git reflog` | Intermediário | ~30 min |
| 05 | [Mantendo o Histórico Limpo com Rebase](./guia-05-mantendo-o-historico-limpo-com-rebase.md) | `git rebase`, `git rebase -i` (`squash`/`fixup`), conflitos no rebase, Fast-Forward e `--force-with-lease` | Intermediário | ~25 min |
| 06 | [Pausando e Resgatando Trabalho com Stash](./guia-06-pausando-e-resgatando-trabalho-com-stash.md) | `git stash push -u -m`, `list`, `show -p`, `pop`, `apply`, `drop` e tratamento de conflitos ao resgatar | Intermediário | ~20 min |

---

## 📋 Pré-requisitos Gerais

Antes de começar os laboratórios, garanta que você tenha:

- **Git instalado** (versão 2.23 ou superior recomendada para suporte a `git switch` e `git restore` — confira com `git --version`).
- **Terminal pronto para uso:**
  - **Linux / macOS:** Bash ou Zsh.
  - **Windows:** **Git Bash** (recomendado para seguir todos os exemplos sem ajustes) ou PowerShell.
- **Base conceitual recomendada:** se encontrar algum termo novo, consulte os [Conceitos de Git](../conceitos/README.md) e a [Referência de Comandos](../comandos/README.md).

---

[⬅️ Voltar: Trilha Git](../README.md) | [📚 Módulo 04](../../README.md) | [Próximo: Guia 01 — Primeiro Repositório ➡️](./guia-01-iniciando-seu-primeiro-repositorio.md)
