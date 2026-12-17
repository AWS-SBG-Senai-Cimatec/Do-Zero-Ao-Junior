# Módulo 04: Versionamento e Colaboração

> 📍 **Trilha:** [Roadmap Principal](../README.md) › **Módulo 04: Versionamento e Colaboração**

> **Trilha Do Zero ao Júnior — AWS Student Builder Group SENAI CIMATEC (2026.2)**  
> **Status:** 🟢 Conteúdo padronizado e disponível para estudo

No desenvolvimento de software profissional, programar sem controle de versões e colaboração em nuvem é impensável. O **Git** é a ferramenta padrão da indústria para registrar a história do código, ramificar funcionalidades e recuperar versões anteriores. Já o **GitHub** é a plataforma colaborativa onde equipes gerenciam demandas, revisam código (*code review*), automatizam entregas e constroem projetos em conjunto.

> [!NOTE]
> Este módulo foi estruturado pensando em quem está na jornada **do zero ao Dev Júnior**: o foco não é memorizar flags obscuras, mas construir um **modelo mental sólido**, dominar os fluxos reais do mercado e ganhar confiança para colaborar em equipe.

---

## 🎯 Objetivos de Aprendizagem

Ao concluir este módulo, você será capaz de:

- Compreender a diferença prática e arquitetural entre **Git** (motor local e distribuído) e **GitHub** (plataforma colaborativa na nuvem).
- Dominar as zonas de trabalho (*Working Directory*, *Staging Area*, *Local Repository* e *Remote*) e o ciclo de vida dos arquivos.
- Escrever commits atômicos e padronizados seguindo **Conventional Commits**.
- Criar e gerenciar **branches**, realizar **merges**, limpar histórico com **rebase** e resolver **conflitos de código** sem medo.
- Desfazer erros com segurança escolhendo entre `restore`, `reset`, `revert`, `stash` e `reflog`.
- Autenticar-se com segurança via **Chave SSH (ED25519)** e gerenciar repositórios remotos (`origin` e `upstream`).
- Trabalhar em equipe usando **Issues**, **Pull Requests**, **Forks**, **Code Review** e **GitHub Flow**.
- Conhecer as principais **estratégias de versionamento** (GitHub Flow, Gitflow e Trunk-based Development) e os recursos do ecossistema GitHub (**Actions**, **Pages**, **Projects** e **Organizations**).

---

## 🗺️ Jornada de Estudo Recomendada

```mermaid
flowchart LR
    A["1. Conceitos de Git"] --> B["2. Fluxo Básico & Revisão"]
    B --> C["3. Guia 01 Git + Guia 01 SSH"]
    C --> D["4. Ramificação & Sincronização"]
    D --> E["5. Histórico & Guias 02-06 Git"]
    E --> F["6. Conceitos & Recursos GitHub"]
    F --> G["7. Guias 02-05 GitHub (PR, Flow, Conflitos)"]
```

> [!TIP]
> Não tente decorar todos os comandos de uma vez. Siga a sequência **Conceitos → Comandos → Guias Práticos** e use a pasta [`git/comandos/`](git/comandos/README.md) como dicionário de consulta rápida sempre que precisar.

---

## 📂 Mapa de Conteúdos do Módulo

O conteúdo está dividido em dois pilares complementares, cada um com seu próprio índice navegável:

| Pilar | O que você encontra | Acesso |
| :--- | :--- | :--- |
| **1. Git** | Fundamentos, modelo mental, dicionário completo de comandos por categoria e 6 laboratórios práticos. | [Explorar Trilha de Git](git/README.md) |
| **2. GitHub** | Colaboração em nuvem, estratégias de equipe, ecossistema (Actions, Pages, Projects, Organizations) e 5 guias práticos. | [Explorar Trilha de GitHub](github/README.md) |

```text
04-versionamento-de-codigo/
├── README.md                               # Você está aqui (índice geral do módulo)
├── git/                                    # O motor local e distribuído
│   ├── README.md                           # Índice da trilha de Git
│   ├── conceitos/                          # 8 artigos de fundamentos e boas práticas
│   ├── comandos/                           # Dicionário prático por categoria
│   │   ├── fluxo-basico/                   # init, clone, status, add, commit
│   │   ├── revisao/                        # log, diff, show
│   │   ├── ramificacao/                    # branch, switch/checkout, merge
│   │   ├── sincronizacao/                  # remote, fetch, pull, push
│   │   └── historico-e-ajustes/            # restore, reset, revert, stash, rebase, cherry-pick
│   └── guias/                              # 6 tutoriais hands-on passo a passo
│
└── github/                                 # A plataforma colaborativa e fluxo em equipe
    ├── README.md                           # Índice da trilha de GitHub
    ├── conceitos/                          # 7 conceitos de colaboração e GFM
    ├── recursos/                           # 4 pilares do ecossistema GitHub
    └── guias/                              # 5 guias práticos de SSH, Open Source, Flow e PRs
```

---

## 📚 1. Git: O Motor de Versionamento

Acesse o índice completo da trilha em **[Git — Visão Geral](git/README.md)**.

### 💡 Conceitos ([`git/conceitos/`](git/conceitos/README.md))

Entenda os porquês antes de memorizar comandos:

| # | Tópico | O que você vai aprender |
| :---: | :--- | :--- |
| **01** | [Sistemas de Controle de Versão](git/conceitos/01-sistemas-de-controle-de-versao.md) | O que é VCS, modelos local/centralizado/distribuído e Git vs. GitHub. |
| **02** | [Como o Git Funciona por Baixo dos Panos](git/conceitos/02-como-o-git-funciona-por-baixo-dos-panos.md) | Snapshots vs. deltas, hashes SHA-1/SHA-256 e objetos (`blob`, `tree`, `commit`, `tag`). |
| **03** | [Zonas de Trabalho e Ciclo de Vida](git/conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md) | Working Directory, Staging Area, Repositório Local/Remoto e estados dos arquivos. |
| **04** | [Configuração, Rastreabilidade e Identidade](git/conceitos/04-configuracao-rastreabilidade-e-identidade.md) | Escopos `--system`/`--global`/`--local`, `core.autocrlf`, `includeIf` e privacidade. |
| **05** | [Anatomia de um Commit e Conventional Commits](git/conceitos/05-anatomia-de-um-commit-e-conventional-commits.md) | Estrutura interna do commit, commits atômicos e mensagens semânticas (`feat`, `fix`, `docs`). |
| **06** | [Branches e Ponteiros (HEAD)](git/conceitos/06-branches-e-ponteiros-head.md) | Branches como ponteiros leves, movimento do `HEAD`, Detached HEAD e `reflog`. |
| **07** | [Estratégias de Integração: Merge vs. Rebase](git/conceitos/07-estrategias-de-integracao-merge-vs-rebase.md) | Fast-forward, 3-way merge, squash, rebase linear e a Regra de Ouro. |
| **08** | [O Arquivo .gitignore](git/conceitos/08-o-arquivo-gitignore.md) | Proteção de segredos (`.env`), padrões glob, `git check-ignore` e desrastreamento seguro. |

### ⚡ Comandos ([`git/comandos/`](git/comandos/README.md))

Referência rápida com sintaxe, flags essenciais, saídas de terminal e alertas de segurança:

- **[Fluxo Básico](git/comandos/fluxo-basico/README.md)**:
  - [`git init`](git/comandos/fluxo-basico/01-git-init.md) — Inicializando um repositório local.
  - [`git clone`](git/comandos/fluxo-basico/02-git-clone.md) — Clonando projetos via SSH ou HTTPS.
  - [`git status`](git/comandos/fluxo-basico/03-git-status.md) — Inspecionando o estado dos arquivos.
  - [`git add`](git/comandos/fluxo-basico/04-git-add.md) — Preparando alterações na Staging Area (incluindo `-p`).
  - [`git commit`](git/comandos/fluxo-basico/05-git-commit.md) — Registrando snapshots com boas mensagens.

- **[Revisão](git/comandos/revisao/README.md)**:
  - [`git log`](git/comandos/revisao/01-git-log.md) — Explorando o histórico (`--oneline`, `--graph`, `--stat`).
  - [`git diff`](git/comandos/revisao/02-git-diff.md) — Comparando Working Directory, Staging Area e commits.
  - [`git show`](git/comandos/revisao/03-git-show.md) — Inspecionando metadados e alterações de um commit específico.

- **[Ramificação](git/comandos/ramificacao/README.md)**:
  - [`git branch`](git/comandos/ramificacao/01-git-branch.md) — Listando, criando, renomeando e removendo branches.
  - [`git switch` e `git checkout`](git/comandos/ramificacao/02-git-switch-e-checkout.md) — Alternando e criando branches com a sintaxe moderna.
  - [`git merge`](git/comandos/ramificacao/03-git-merge.md) — Integrando ramificações e lidando com conflitos.

- **[Sincronização](git/comandos/sincronizacao/README.md)**:
  - [`git remote`](git/comandos/sincronizacao/01-git-remote.md) — Gerenciando conexões `origin` e `upstream`.
  - [`git fetch`](git/comandos/sincronizacao/02-git-fetch.md) — Baixando atualizações remotas sem alterar o código local.
  - [`git pull`](git/comandos/sincronizacao/03-git-pull.md) — Baixando e integrando alterações remotas (`--rebase`, `--ff-only`).
  - [`git push`](git/comandos/sincronizacao/04-git-push.md) — Enviando commits locais e tags para o remoto com segurança.

- **[Histórico e Ajustes](git/comandos/historico-e-ajustes/README.md)**:
  - [`git restore`](git/comandos/historico-e-ajustes/01-git-restore.md) — Descartando alterações locais ou tirando arquivos do stage.
  - [`git reset`](git/comandos/historico-e-ajustes/02-git-reset.md) — Movendo ponteiros (`--soft`, `--mixed`, `--hard`) e resgate via `reflog`.
  - [`git revert`](git/comandos/historico-e-ajustes/03-git-revert.md) — Desfazendo commits públicos sem reescrever histórico.
  - [`git stash`](git/comandos/historico-e-ajustes/04-git-stash.md) — Pausando e retomando trabalho inacabado (`-u`, `pop`, `apply`).
  - [`git rebase`](git/comandos/historico-e-ajustes/05-git-rebase.md) — Reaplicando commits e limpando histórico com rebase interativo (`-i`).
  - [`git cherry-pick`](git/comandos/historico-e-ajustes/06-git-cherry-pick.md) — Aplicando commits pontuais entre branches.

### 🛠️ Guias Práticos de Git ([`git/guias/`](git/guias/README.md))

Laboratórios reproduzíveis ponta a ponta:

1. **[Guia 01: Iniciando seu Primeiro Repositório do Zero](git/guias/guia-01-iniciando-seu-primeiro-repositorio.md)**
2. **[Guia 02: Fluxo de Trabalho com Feature Branches](git/guias/guia-02-fluxo-de-trabalho-com-feature-branches.md)**
3. **[Guia 03: Resolvendo Conflitos de Merge Passo a Passo](git/guias/guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md)**
4. **[Guia 04: Desfazendo Erros e Salvando seu Dia](git/guias/guia-04-desfazendo-erros-e-salvando-seu-dia.md)**
5. **[Guia 05: Mantendo o Histórico Limpo com Rebase](git/guias/guia-05-mantendo-o-historico-limpo-com-rebase.md)**
6. **[Guia 06: Pausando e Resgatando Trabalho com Stash](git/guias/guia-06-pausando-e-resgatando-trabalho-com-stash.md)**

---

## 🌐 2. GitHub: A Plataforma Colaborativa

Acesse o índice completo da trilha em **[GitHub — Visão Geral](github/README.md)**.

### 💡 Conceitos ([`github/conceitos/`](github/conceitos/README.md))

| # | Tópico | O que você vai aprender |
| :---: | :--- | :--- |
| **01** | [Repositories](github/conceitos/01-repositories.md) | Público vs. privado, licenças (MIT, Apache, GPL), arquivos especiais e Releases. |
| **02** | [Issues](github/conceitos/02-issues.md) | Bug reports, labels, milestones, templates e fechamento automático via PR. |
| **03** | [Pull Requests](github/conceitos/03-pull-requests.md) | Base vs. Compare, diffs, Draft PRs, status checks e estratégias de merge. |
| **04** | [Fork](github/conceitos/04-fork.md) | Fork vs. Clone, dinâmica Open Source, `origin` vs. `upstream` e sincronização. |
| **05** | [Code Review](github/conceitos/05-code-review.md) | Cultura construtiva, `Approve`/`Request changes`, sugestões em linha e `CODEOWNERS`. |
| **06** | [Estratégias de Versionamento](github/conceitos/06-estrategias-versionamento.md) | GitHub Flow, Gitflow, Trunk-based Development (feature flags) e CI/CD. |
| **07** | [GitHub Flavored Markdown (GFM)](github/conceitos/07-github-flavored-markdown.md) | Tabelas, task lists, blocos de código, alertas nativos e diagramas Mermaid. |

### ⚙️ Recursos e Ferramentas ([`github/recursos/`](github/recursos/README.md))

| # | Recurso | O que você vai aprender |
| :---: | :--- | :--- |
| **01** | [GitHub Actions](github/recursos/01-actions.md) | Workflows YAML, jobs, steps, runners, secrets, matrix e CI/CD. |
| **02** | [GitHub Pages](github/recursos/02-pages.md) | Sites de usuário e de projeto, publicação com Actions e domínio customizado. |
| **03** | [GitHub Projects](github/recursos/03-github-projects.md) | Quadros Kanban, tabelas, roadmaps, campos customizados e automações com Issues/PRs. |
| **04** | [GitHub Organizations](github/recursos/04-github-organizations.md) | Hierarquia, Teams, níveis de acesso, 2FA, Repository Rulesets e `CODEOWNERS`. |

### 🛠️ Guias Práticos de GitHub ([`github/guias/`](github/guias/README.md))

1. **[Guia 01: Configurando Chave SSH do Zero](github/guias/guia-01-configurando-chave-ssh-do-zero.md)** — Par ED25519, `ssh-agent` (Linux/Git Bash/PowerShell/macOS) e migração HTTPS → SSH.
2. **[Guia 02: Contribuindo em Projeto Open Source (Fork & PR)](github/guias/guia-02-contribuindo-em-projeto-open-source-fork-e-pr.md)** — Fork, Clone SSH, `upstream`, `good first issue`, PR e Sync fork.
3. **[Guia 03: Fluxo em Equipe (GitHub Flow) na Prática](github/guias/guia-03-fluxo-em-equipe-github-flow-na-pratica.md)** — Da abertura da Issue ao merge com revisão de pares.
4. **[Guia 04: Criando um Perfil e README de Destaque](github/guias/guia-04-criando-um-perfil-e-readme-de-destaque.md)** — Repositório especial, bio, Pinned Repositories e portfólio atrativo.
5. **[Guia 05: Resolvendo Conflitos de PR no GitHub](github/guias/guia-05-resolvendo-conflitos-de-pr-no-github.md)** — Resolução via interface web e via terminal (`merge` vs. `rebase` + `--force-with-lease`).

---

## ✅ Checklist de Conclusão do Módulo

Use esta lista para acompanhar sua evolução ao longo do módulo:

- [ ] Entendi a diferença entre Git e GitHub e o ciclo de vida dos arquivos nas 3 zonas locais.
- [ ] Configurei meu nome, e-mail e chave SSH (ED25519) no GitHub.
- [ ] Criei um repositório, fiz commits atômicos com Conventional Commits e configurei um `.gitignore`.
- [ ] Criei feature branches, fiz merge e resolvi ao menos um conflito de código na prática.
- [ ] Sei escolher entre `restore`, `reset`, `revert`, `stash` e `reflog` quando algo dá errado.
- [ ] Abri um Pull Request bem documentado em GFM e compreendo o processo de Code Review.

---

## 📚 Materiais e Leituras Recomendadas

- 🌐 **AWS SBG CIMATEC**: [Hub de Materiais Recomendados](https://awssbgcimateclanding.vercel.app/)
- 📖 **Livro Gratuito**: [Pro Git Book (Scott Chacon e Ben Straub)](https://git-scm.com/book/pt-br/v2) — A referência definitiva em português.
- 🎮 **Simulador Interativo**: [Learn Git Branching](https://learngitbranching.js.org/?locale=pt_BR) — Prática visual interativa de branches, merge, rebase e cherry-pick.
- 📜 **Padrão de Mensagens**: [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/) — Convenção semântica adotada pela indústria.
- 📘 **Documentação Oficial**: [GitHub Docs](https://docs.github.com/pt) — Referência oficial de PRs, SSH, Actions, Pages, Projects e Organizations.

---

[⬅️ Voltar para o Roadmap Principal](../README.md) | [🚀 Começar por Git](git/README.md) | [🌐 Ir para GitHub](github/README.md)
