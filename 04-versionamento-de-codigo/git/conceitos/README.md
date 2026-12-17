# Conceitos Fundamentais do Git

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › Conceitos

Antes de memorizar comandos no terminal, vale entender **como o Git pensa**. Esta trilha de 8 leituras constrói a base conceitual necessária para você versionar código com segurança, ler históricos sem medo e colaborar em projetos profissionais.

---

## 📚 Índice dos Conceitos

| # | Tópico | O que você vai aprender |
| :---: | :--- | :--- |
| **01** | **[Sistemas de Controle de Versão](./01-sistemas-de-controle-de-versao.md)** | O problema do versionamento manual, evolução dos VCS (local, centralizado e distribuído) e a diferença entre Git e GitHub. |
| **02** | **[Como o Git Funciona por Baixo dos Panos](./02-como-o-git-funciona-por-baixo-dos-panos.md)** | Snapshots vs. deltas, hashes SHA-1 e SHA-256, os 4 objetos internos (`blob`, `tree`, `commit`, `tag`) e inspeção com `git cat-file`. |
| **03** | **[Zonas e Ciclo de Vida de Arquivos](./03-zonas-e-ciclo-de-vida-de-arquivos.md)** | As 4 zonas de trabalho, os 4 estados dos arquivos, arquivos simultaneamente *Staged* e *Modified*, e os comandos modernos (`switch`, `restore`, `fetch`). |
| **04** | **[Configuração, Rastreabilidade e Identidade](./04-configuracao-rastreabilidade-e-identidade.md)** | Escopos `--system`, `--global` e `--local`, `core.autocrlf`, múltiplas identidades com `includeIf`, Author vs. Committer e privacidade de e-mail. |
| **05** | **[Anatomia de um Commit e Conventional Commits](./05-anatomia-de-um-commit-e-conventional-commits.md)** | Estrutura interna de um commit, princípio do commit atômico, `git add -p` e o padrão semântico Conventional Commits. |
| **06** | **[Branches e Ponteiros (HEAD)](./06-branches-e-ponteiros-head.md)** | Branches como ponteiros leves de 41 bytes, `HEAD`, `HEAD~1` vs. `HEAD^`, remote-tracking branches e recuperação de *Detached HEAD* com `reflog`. |
| **07** | **[Estratégias de Integração: Merge vs. Rebase](./07-estrategias-de-integracao-merge-vs-rebase.md)** | Fast-Forward, 3-Way Merge, `--no-ff`, `--squash`, resolução de conflitos, Rebase linear, `--force-with-lease` e a Regra de Ouro do Rebase. |
| **08** | **[O Arquivo .gitignore](./08-o-arquivo-gitignore.md)** | O que nunca versionar, padrões glob, `.gitignore` global, `.git/info/exclude`, templates, `git rm --cached` e resposta a vazamento de segredos. |

---

> [!TIP]
> **Como aproveitar melhor esta trilha:** leia na ordem de `01` a `08` e marque o checklist de revisão ao final de cada arquivo. Cada conceito se apoia no anterior.

---

[⬅️ Voltar para Git](../README.md) | [Começar: 01. Sistemas de Controle de Versão ➡️](./01-sistemas-de-controle-de-versao.md)
