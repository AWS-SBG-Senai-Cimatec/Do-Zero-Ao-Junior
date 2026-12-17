# ⌨️ Referência de Comandos Git

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › **Comandos**

Este índice reúne os comandos essenciais do Git organizados por **etapa do fluxo de trabalho**, do primeiro `git init` até operações avançadas de sincronização e ajuste de histórico.

---

## 🗺️ Visão Geral do Fluxo de Comandos

```mermaid
flowchart LR
    A["1. Fluxo Básico<br/>init · clone · status · add · commit"] --> B["2. Revisão<br/>log · diff · show"]
    B --> C["3. Ramificação<br/>branch · switch · merge"]
    C --> D["4. Sincronização<br/>remote · fetch · pull · push"]
    D --> E["5. Histórico e Ajustes<br/>restore · reset · revert · stash · rebase · cherry-pick"]
```

---

## 📚 Categorias de Comandos

| # | Categoria | Foco Principal | Comandos Cobertos |
| :--- | :--- | :--- | :--- |
| 1 | [**Fluxo Básico**](./fluxo-basico/README.md) | Criar/clonar repositórios e registrar snapshots locais | `git init`, `git clone`, `git status`, `git add`, `git commit` |
| 2 | [**Revisão**](./revisao/README.md) | Auditar histórico, comparar alterações e inspecionar commits | `git log`, `git diff`, `git show` |
| 3 | [**Ramificação**](./ramificacao/README.md) | Trabalhar em paralelo com branches e integrá-las | `git branch`, `git switch`, `git checkout`, `git merge` |
| 4 | [**Sincronização**](./sincronizacao/README.md) | Conectar e trocar código com repositórios remotos | `git remote`, `git fetch`, `git pull`, `git push` |
| 5 | [**Histórico e Ajustes**](./historico-e-ajustes/README.md) | Desfazer mudanças, pausar trabalho e reorganizar commits | `git restore`, `git reset`, `git revert`, `git stash`, `git rebase`, `git cherry-pick` |

---

## 🧭 Índice Rápido por Comando

### 1. [Fluxo Básico](./fluxo-basico/README.md)
- [`01. git init`](./fluxo-basico/01-git-init.md) — Inicialização de repositórios locais
- [`02. git clone`](./fluxo-basico/02-git-clone.md) — Clonagem de repositórios remotos
- [`03. git status`](./fluxo-basico/03-git-status.md) — Inspeção do estado do repositório
- [`04. git add`](./fluxo-basico/04-git-add.md) — Preparação de alterações na *staging area*
- [`05. git commit`](./fluxo-basico/05-git-commit.md) — Registro permanente de snapshots no histórico

### 2. [Revisão](./revisao/README.md)
- [`01. git log`](./revisao/01-git-log.md) — Visualização do histórico de commits
- [`02. git diff`](./revisao/02-git-diff.md) — Comparação linha por linha de alterações
- [`03. git show`](./revisao/03-git-show.md) — Inspeção detalhada de um commit ou objeto

### 3. [Ramificação](./ramificacao/README.md)
- [`01. git branch`](./ramificacao/01-git-branch.md) — Listagem, criação, renomeação e exclusão de branches
- [`02. git switch e git checkout`](./ramificacao/02-git-switch-e-checkout.md) — Navegação moderna e legada entre branches
- [`03. git merge`](./ramificacao/03-git-merge.md) — Mesclagem de branches e resolução de conflitos

### 4. [Sincronização](./sincronizacao/README.md)
- [`01. git remote`](./sincronizacao/01-git-remote.md) — Gerenciamento de repositórios remotos
- [`02. git fetch`](./sincronizacao/02-git-fetch.md) — Download seguro de atualizações sem mesclar
- [`03. git pull`](./sincronizacao/03-git-pull.md) — Download e integração de alterações remotas
- [`04. git push`](./sincronizacao/04-git-push.md) — Envio de commits locais para o remoto

### 5. [Histórico e Ajustes](./historico-e-ajustes/README.md)
- [`01. git restore`](./historico-e-ajustes/01-git-restore.md) — Restauração de arquivos no diretório de trabalho ou *staging area*
- [`02. git reset`](./historico-e-ajustes/02-git-reset.md) — Movimentação do ponteiro de branch e desfazimento de commits locais
- [`03. git revert`](./historico-e-ajustes/03-git-revert.md) — Reversão segura de commits já compartilhados
- [`04. git stash`](./historico-e-ajustes/04-git-stash.md) — Armazenamento temporário de alterações não commitadas
- [`05. git rebase`](./historico-e-ajustes/05-git-rebase.md) — Reaplicação linear de commits sobre outra base
- [`06. git cherry-pick`](./historico-e-ajustes/06-git-cherry-pick.md) — Aplicação pontual de commits específicos entre branches

---

> [!TIP]
> Se você está começando agora, siga a trilha na ordem numérica (de **1. Fluxo Básico** até **5. Histórico e Ajustes**) e consulte os [Guias Práticos](../guias/guia-01-iniciando-seu-primeiro-repositorio.md) para colocar tudo em prática.

---

[⬅️ Voltar para Git](../README.md) | [Próximo: Fluxo Básico ➡️](./fluxo-basico/README.md)
