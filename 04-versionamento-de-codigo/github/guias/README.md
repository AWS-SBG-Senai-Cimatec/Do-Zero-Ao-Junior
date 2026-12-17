# Guias Práticos de GitHub

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › Guias Práticos

Bem-vindo(a) aos **Guias Práticos de GitHub**! Aqui você coloca a mão na massa para dominar as rotinas reais de quem trabalha com desenvolvimento de software: desde configurar sua autenticação com segurança até contribuir em projetos Open Source, colaborar em equipe com GitHub Flow, montar um perfil que chama atenção de recrutadores e resolver conflitos em Pull Requests sem pânico.

---

## 🎯 Objetivos da Trilha Prática

Ao concluir os 5 guias desta pasta, você será capaz de:

- Configurar chaves SSH para autenticar no GitHub com segurança no Linux, Windows e macOS.
- Contribuir em repositórios Open Source usando **Fork**, remoto `upstream` e **Pull Requests**.
- Trabalhar em equipe seguindo o **GitHub Flow** completo (da Issue ao Merge e limpeza da branch).
- Transformar seu perfil do GitHub em um portfólio profissional com README especial e repositórios fixados.
- Resolver conflitos de Pull Request tanto pela interface web quanto pelo terminal (`merge` e `rebase` com `--force-with-lease`).

---

## 📋 Pré-requisitos Gerais

Antes de iniciar os guias práticos, recomendamos que você tenha:

- Uma conta gratuita no [GitHub](https://github.com/).
- O Git instalado e configurado com seu nome e e-mail ([Configuração, rastreabilidade e identidade](../../git/conceitos/04-configuracao-rastreabilidade-e-identidade.md)).
- Familiaridade com comandos básicos de Git (`status`, `add`, `commit`, `branch`, `switch`, `pull` e `push`) — consulte os [Comandos de Git](../../git/comandos/README.md) sempre que precisar.
- Leitura prévia dos [Conceitos de GitHub](../README.md) (Repositories, Issues, Pull Requests, Fork e Code Review).

---

## 🗺️ Jornada Prática

```mermaid
flowchart LR
    G1["Guia 01: Chave SSH"] --> G2["Guia 02: Open Source (Fork e PR)"]
    G2 --> G3["Guia 03: Equipe (GitHub Flow)"]
    G3 --> G4["Guia 04: Perfil e README"]
    G3 --> G5["Guia 05: Conflitos de PR"]
```

> [!TIP]
> Siga a ordem numérica se esta for sua primeira vez usando o GitHub em projetos colaborativos. Caso já tenha a chave SSH configurada, você pode ir direto ao guia que precisa consultar no momento.

---

## 📚 Índice de Guias

| Guia | Título | Foco Prático | Pré-requisitos Principais |
| --- | --- | --- | --- |
| **01** | [Configurando uma Chave SSH do Zero](./guia-01-configurando-chave-ssh-do-zero.md) | Gerar par Ed25519, configurar `ssh-agent`, cadastrar no GitHub e migrar HTTPS → SSH | Conta no GitHub e Git instalado |
| **02** | [Contribuindo em Projetos Open Source](./guia-02-contribuindo-em-projeto-open-source-fork-e-pr.md) | Fork, clone via SSH, remoto `upstream`, `Sync fork`, branch e abertura de PR | [Guia 01](./guia-01-configurando-chave-ssh-do-zero.md) e [Conceito de Fork](../conceitos/04-fork.md) |
| **03** | [Fluxo em Equipe: GitHub Flow na Prática](./guia-03-fluxo-em-equipe-github-flow-na-pratica.md) | Fluxo de 9 etapas (Issue → Branch → PR → Review → Estratégias de Merge → Limpeza) | [Issues](../conceitos/02-issues.md), [PRs](../conceitos/03-pull-requests.md) e [Code Review](../conceitos/05-code-review.md) |
| **04** | [Criando um Perfil e README de Destaque](./guia-04-criando-um-perfil-e-readme-de-destaque.md) | Repositório especial, foto/bio, Pinned Repositories, badges confiáveis e teste dos 10s | [GitHub Flavored Markdown](../conceitos/07-github-flavored-markdown.md) |
| **05** | [Resolvendo Conflitos de PR no GitHub](./guia-05-resolvendo-conflitos-de-pr-no-github.md) | Resolução via Web e Terminal, marcadores em `merge` vs `rebase` e `--force-with-lease` | [Guia 03](./guia-03-fluxo-em-equipe-github-flow-na-pratica.md) e [Merge vs Rebase](../../git/conceitos/07-estrategias-de-integracao-merge-vs-rebase.md) |

---

[⬅️ Anterior: GitHub](../README.md) | [📚 Módulo 04](../../README.md) | [Próximo: Guia 01 — Configurando Chave SSH ➡️](./guia-01-configurando-chave-ssh-do-zero.md)
