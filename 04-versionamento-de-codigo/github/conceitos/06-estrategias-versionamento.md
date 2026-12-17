# 06. Estratégias de Versionamento

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Conceitos](./README.md)

Saber usar `git branch`, `git merge` e Pull Requests é só metade do caminho. Quando várias pessoas desenvolvem no mesmo repositório, a equipe precisa combinar **como** as branches serão organizadas: quais existem permanentemente, de onde nascem, para onde voltam e quando o código vai para produção.

Esse combinado é chamado de **estratégia de versionamento** (*branching strategy*). Não existe um único modelo ideal — a escolha depende do tamanho da equipe, da frequência de entregas e do tipo de software.

---

## 1. GitHub Flow

É o fluxo mais simples e um dos mais usados em aplicações web modernas e equipes com entregas frequentes. Possui **uma única branch permanente**, a `main`, que deve estar sempre estável e pronta para deploy.

O ciclo funciona em 6 passos:

1. Criar uma **branch curta** a partir da `main` com nome descritivo (ex.: `feat/tela-login`).
2. Fazer commits pequenos e focados nessa branch.
3. Abrir um **Pull Request** assim que houver algo revisável.
4. Passar por **Code Review** e pelas verificações automáticas (CI).
5. Fazer o **merge** na `main`.
6. Realizar o **deploy** e remover a branch temporária.

```mermaid
gitGraph
    commit id: "main estável"
    branch feat/tela-login
    checkout feat/tela-login
    commit id: "feat: estrutura da tela"
    commit id: "feat: validação de login"
    checkout main
    merge feat/tela-login id: "PR aprovada"
    commit id: "deploy"
```

> [!TIP]
> **Quando usar:** times pequenos e médios, aplicações web e entregas contínuas. É o modelo adotado como padrão nesta trilha.

---

## 2. Gitflow

Modelo clássico criado por Vincent Driessen em 2010, baseado em **duas branches permanentes** (`main` e `develop`) e branches de apoio com papéis específicos:

| Branch | Tipo | Função |
| :--- | :--- | :--- |
| `main` | Permanente | Guarda apenas versões oficialmente lançadas em produção (marcadas com tags) |
| `develop` | Permanente | Reúne as funcionalidades integradas para o próximo lançamento |
| `feature/*` | Temporária | Nasce da `develop` para desenvolver uma funcionalidade e retorna para ela |
| `release/*` | Temporária | Nasce da `develop` para preparar um lançamento (ajustes finais e testes) |
| `hotfix/*` | Temporária | Nasce da `main` para corrigir um bug crítico em produção e volta para `main` e `develop` |

```mermaid
gitGraph
    commit id: "v1.0" tag: "v1.0"
    branch develop
    checkout develop
    commit id: "início develop"
    branch feature/busca
    checkout feature/busca
    commit id: "feat: busca"
    checkout develop
    merge feature/busca
    branch release/1.1
    checkout release/1.1
    commit id: "ajustes finais"
    checkout main
    merge release/1.1 tag: "v1.1"
    checkout develop
    merge release/1.1
    checkout main
    branch hotfix/erro-login
    checkout hotfix/erro-login
    commit id: "fix: corrige login"
    checkout main
    merge hotfix/erro-login tag: "v1.1.1"
    checkout develop
    merge hotfix/erro-login
```

**Quando faz sentido:** softwares com **versões lançadas em datas planejadas** e múltiplas versões mantidas em paralelo (como aplicativos desktop, bibliotecas versionadas ou sistemas embarcados).

> [!NOTE]
> O próprio autor do Gitflow (Vincent Driessen) adicionou uma nota de reflexão ao artigo original recomendando que equipes que praticam entrega contínua em aplicações web adotem fluxos mais simples, como o **GitHub Flow**, evitando a sobrecarga de branches de longa duração.

---

## 3. Trunk-based Development

Nesta abordagem, toda a equipe integra continuamente em **uma única linha principal**, o *trunk* (`main`). Quando branches são usadas, elas são **ultracurtas** (duram horas ou, no máximo, 1 a 2 dias) e retornam rapidamente para a `main`.

Para permitir que código ainda incompleto seja integrado sem afetar os usuários finais, utilizam-se **feature flags** (*feature toggles*): o recurso entra desligado em produção e só é ativado quando estiver validado.

```python
if feature_flags.is_enabled("novo_checkout"):
    mostrar_novo_checkout()
else:
    mostrar_checkout_atual()
```

> [!WARNING]
> O Trunk-based Development reduz drasticamente conflitos de merge e acelera entregas, mas **exige** uma suíte sólida de testes automatizados, CI rápido e disciplina para remover feature flags antigas depois que o recurso é estabilizado.

---

## 4. Comparativo entre as Estratégias

| Característica | GitHub Flow | Gitflow | Trunk-based Development |
| :--- | :--- | :--- | :--- |
| **Branches permanentes** | 1 (`main`) | 2 (`main` e `develop`) | 1 (`main` / trunk) |
| **Duração das branches** | Curta (dias) | Variável (pode ser longa) | Ultracurta (horas) |
| **Frequência de deploy** | Alta | Planejada por release | Muito alta (contínua) |
| **Complexidade** | Baixa | Alta | Baixa na estrutura, alta em maturidade de testes |
| **Indicado para** | Aplicações web, times pequenos e médios | Produtos com releases agendadas e múltiplas versões | Times com CI/CD maduro e testes automatizados fortes |

---

## 5. Conexão com a Integração Contínua (CI)

A **Integração Contínua (CI)** executa automaticamente build, linter e testes a cada alteração enviada ao repositório (no GitHub, normalmente via [GitHub Actions](../recursos/01-actions.md)).

A estratégia de branches define **quando** o pipeline roda e **o que** ele protege:

- No **GitHub Flow**, o CI roda em cada Pull Request e na `main`. Com regras de proteção exigindo *status checks*, o merge só acontece se tudo passar.
- No **Gitflow**, costuma haver pipelines distintos para `develop` (testes de integração) e `release/*` (testes completos e empacotamento).
- No **Trunk-based**, o CI é o coração do fluxo: como todo mundo integra o tempo todo, um pipeline rápido e confiável é indispensável para manter a `main` saudável.

```mermaid
flowchart LR
    A["Push ou Pull Request"] --> B["Pipeline de CI"]
    B --> C{"Testes passaram?"}
    C -- "Sim" --> D["Merge liberado"]
    C -- "Não" --> E["Corrigir e enviar novo commit"]
    E --> A
    D --> F["Deploy"]
```

---

## 6. Exemplo Prático de Escolha

Um time de 5 pessoas mantém uma aplicação web que recebe melhorias toda semana, com apenas um ambiente de produção e sem necessidade de sustentar versões antigas em paralelo.

A escolha mais natural é o **GitHub Flow**: `main` protegida, branches curtas (`feat/...`, `fix/...`), Pull Request com revisão e CI obrigatório. Caso o time cresça e alcance alta cobertura de testes automatizados, pode evoluir gradualmente para **Trunk-based Development** com feature flags.

---

## ✅ Checklist de Revisão

- [ ] Entendo o ciclo completo do **GitHub Flow** e por que ele é ideal para entregas frequentes.
- [ ] Sei o papel das branches `main`, `develop`, `feature/*`, `release/*` e `hotfix/*` no **Gitflow**.
- [ ] Compreendo como o **Trunk-based Development** usa branches ultracurtas e **feature flags**.
- [ ] Consigo comparar as três estratégias e justificar qual se encaixa melhor em um cenário real.
- [ ] Entendo como o **CI** protege a branch principal dentro da estratégia escolhida.

---

## 📚 Referências

- [GitHub Docs: GitHub Flow](https://docs.github.com/pt/get-started/using-github/github-flow)
- [Vincent Driessen: A successful Git branching model (Gitflow)](https://nvie.com/posts/a-successful-git-branching-model/)
- [Trunk Based Development](https://trunkbaseddevelopment.com/)
- [GitHub Docs: Sobre integração contínua com GitHub Actions](https://docs.github.com/pt/actions/about-github-actions/about-continuous-integration-with-github-actions)

---

[⬅️ Anterior: 05. Code Review](05-code-review.md) | [📚 Índice](./README.md) | [Próximo: 07. GitHub Flavored Markdown ➡️](07-github-flavored-markdown.md)
