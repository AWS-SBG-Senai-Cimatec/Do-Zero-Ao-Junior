# 💡 Conceitos de GitHub

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › **Conceitos**

Esta seção apresenta os pilares conceituais do trabalho colaborativo no GitHub. Entender esses conceitos é essencial antes de abrir seu primeiro Pull Request ou contribuir em projetos em equipe e Open Source.

---

## 📋 Índice de Conteúdos

| # | Tópico | O que você vai aprender |
| :---: | :--- | :--- |
| **01** | **[Repositórios no GitHub](./01-repositories.md)** | Visibilidade (público vs. privado), licenças de software, arquivos essenciais (`README.md`, `.gitignore`, `LICENSE`), relação local vs. remoto e Releases. |
| **02** | **[GitHub Issues](./02-issues.md)** | Registro de bugs e melhorias, estrutura de um bom relato, Labels, Milestones, Assignees, templates, menções e vínculo automático com Pull Requests. |
| **03** | **[Pull Requests (PR)](./03-pull-requests.md)** | Fluxo de proposta de alterações, Base vs. Compare, Draft PRs, fechamento automático de Issues, estratégias de merge e verificações de CI. |
| **04** | **[Fork e Contribuição Open Source](./04-fork.md)** | Diferença entre Fork e Clone, dinâmica Fork + PR, sincronização com `upstream`, regras de visibilidade e boas práticas em código aberto. |
| **05** | **[Code Review](./05-code-review.md)** | Cultura de revisão técnica, tipos de parecer (`Approve`, `Request changes`, `Comment`), sugestões em linha, `CODEOWNERS` e comunicação empática. |
| **06** | **[Estratégias de Versionamento](./06-estrategias-versionamento.md)** | GitHub Flow, Gitflow, Trunk-based Development, feature flags e como cada modelo se conecta à Integração Contínua (CI). |
| **07** | **[GitHub Flavored Markdown (GFM)](./07-github-flavored-markdown.md)** | Sintaxe de títulos, tabelas, task lists, blocos de código, alertas nativos, diagramas Mermaid e formatação profissional de READMEs e PRs. |

---

## 🔄 Como os Conceitos se Conectam

```mermaid
flowchart LR
    R["01. Repositório"] --> I["02. Issue"]
    I --> F["04. Fork / Branch"]
    F --> PR["03. Pull Request"]
    PR --> CR["05. Code Review"]
    CR --> M["06. Estratégia de Merge"]
    GFM["07. GFM"] -. "Documenta e comunica" .-> R
    GFM -.-> I
    GFM -.-> PR
```

> [!NOTE]
> Siga a numeração de `01` a `07` para construir a base completa de forma progressiva. Ao finalizar, avance para a seção de [Recursos](../recursos/README.md).

---

[⬅️ Anterior: Trilha de GitHub](../README.md) | [Próximo: 01. Repositórios no GitHub ➡️](./01-repositories.md)
