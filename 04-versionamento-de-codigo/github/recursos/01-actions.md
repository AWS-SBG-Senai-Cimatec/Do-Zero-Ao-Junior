# 01. GitHub Actions

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Recursos](./README.md)

O **GitHub Actions** é a plataforma nativa de automação e **CI/CD** do GitHub. Com ela, você automatiza tarefas repetitivas — como rodar testes, verificar formatação de código (*lint*), gerar builds e publicar aplicações — sempre que um evento acontece no repositório.

As automações são descritas em arquivos **YAML** armazenados dentro da pasta `.github/workflows/`.

---

## 1. Como o GitHub Actions Funciona

```mermaid
flowchart LR
    E["Evento<br/>(push, pull_request,<br/>schedule, manual)"] --> W["Workflow<br/>(.github/workflows/ci.yml)"]
    W --> J1["Job 1: Lint & Testes<br/>(Runner: ubuntu-latest)"]
    W --> J2["Job 2: Build<br/>(Runner: ubuntu-latest)"]
    J1 --> S1["Step 1: Checkout<br/>Step 2: Setup<br/>Step 3: Run tests"]
    J2 --> S2["Step 1: Checkout<br/>Step 2: Build<br/>Step 3: Upload Artifact"]
```

### Conceitos Principais

| Conceito | O que é | Exemplo |
| :--- | :--- | :--- |
| **Event (Evento)** | Gatilho que dispara a automação | `push`, `pull_request`, `workflow_dispatch`, `schedule` |
| **Workflow** | Processo automatizado completo definido em um arquivo `.yml` | `.github/workflows/ci.yml` |
| **Job** | Conjunto de etapas executadas na mesma máquina (por padrão, jobs rodam em paralelo) | `testes`, `build`, `deploy` |
| **Step** | Etapa individual dentro de um job (um comando shell `run` ou uma `uses` Action) | `npm ci`, `npm test` |
| **Action** | Bloco reutilizável criado pelo GitHub ou pela comunidade | `actions/checkout@v4`, `actions/setup-node@v4` |
| **Runner** | Máquina virtual (ou servidor próprio) onde o job é executado | `ubuntu-latest`, `windows-latest`, `macos-latest` |

---

## 2. Gatilhos (`on`) Mais Usados

A seção `on` define **quando** o workflow será disparado:

- `push`: executa quando commits são enviados para branches ou tags específicas.
- `pull_request`: executa quando um PR é aberto, sincronizado (novo commit) ou reaberto.
- `workflow_dispatch`: cria um botão **Run workflow** na interface do GitHub para execução manual (podendo até receber parâmetros).
- `schedule`: executa em horários agendados usando expressão **cron** (sempre em UTC), útil para rotinas noturnas ou verificações periódicas.

---

## 3. Exemplo Prático: CI para um Projeto Node.js

Salve o arquivo em `.github/workflows/ci.yml`:

```yaml
name: CI - Testes e Qualidade

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch: # Permite rodar manualmente pela aba Actions
  schedule:
    - cron: "0 3 * * 1" # Toda segunda-feira às 03:00 UTC

jobs:
  testes:
    runs-on: ubuntu-latest

    strategy:
      matrix:
        node-version: [20, 22] # Executa o job nas duas versões do Node.js

    steps:
      - name: Baixar o código do repositório
        uses: actions/checkout@v4

      - name: Configurar Node.js com cache de dependências
        uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node-version }}
          cache: "npm"

      - name: Instalar dependências
        run: npm ci

      - name: Verificar estilo do código (Lint)
        run: npm run lint

      - name: Executar testes
        run: npm test
        env:
          API_TOKEN: ${{ secrets.API_TOKEN }}

      - name: Salvar relatório de cobertura (Artifact)
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: coverage-node-${{ matrix.node-version }}
          path: coverage/
```

---

## 4. Recursos Essenciais no Dia a Dia

### `secrets` (`${{ secrets.* }}`)
Nunca escreva chaves de API, senhas ou credenciais de nuvem diretamente no YAML. Cadastre-as em **Settings → Secrets and variables → Actions** e referencie como `${{ secrets.NOME_DO_SEGREDO }}`. O GitHub mascara esses valores automaticamente nos logs.

> [!CAUTION]
> Evite imprimir variáveis de ambiente inteiras nos logs (como `env` ou `printenv`). Mesmo com mascaramento automático, expor segredos em logs ou PRs de forks externos é um risco grave de segurança.

### `matrix` (Matriz de Execução)
Permite testar o mesmo código em múltiplas combinações (versões de Python/Node, sistemas operacionais Linux/Windows/macOS) sem duplicar código YAML.

### Cache de Dependências
Instalar todas as bibliotecas do zero a cada execução consome tempo. Actions oficiais como `actions/setup-node`, `actions/setup-python` e `actions/cache` reaproveitam o cache entre execuções, deixando o pipeline bem mais rápido.

### Artifacts (Artefatos)
Arquivos gerados durante um job — como relatórios de teste, builds compilados ou capturas de tela de testes E2E — podem ser salvos com `actions/upload-artifact` para download na interface do GitHub ou reutilização em outro job (`actions/download-artifact`).

### Logs e Depuração
Todas as execuções ficam registradas na aba **Actions** do repositório. Clicando em uma execução e depois em um job, você inspeciona o log detalhado de cada step para identificar exatamente qual comando falhou e por quê.

---

## 5. CI vs. CD

| Termo | Significado | Papel no GitHub Actions |
| :--- | :--- | :--- |
| **CI** (*Continuous Integration*) | Integração Contínua | Validar automaticamente cada alteração (lint, build, testes unitários e de integração) antes do merge. |
| **CD** (*Continuous Delivery / Deployment*) | Entrega / Implantação Contínua | Publicar automaticamente o código aprovado em staging, produção, containers ou [GitHub Pages](./02-pages.md). |

> [!TIP]
> Combine o GitHub Actions com regras de proteção da `main` (*Status Checks obrigatórios*) para garantir que nenhum PR com testes quebrados seja mesclado.

---

## ✅ Checklist de Revisão

- [ ] Sei que workflows ficam em `.github/workflows/` no formato YAML.
- [ ] Entendo a hierarquia **Evento → Workflow → Jobs → Steps** executados em um **Runner**.
- [ ] Conheço os gatilhos `push`, `pull_request`, `workflow_dispatch` e `schedule`.
- [ ] Sei proteger credenciais usando `${{ secrets.* }}` e acelerar pipelines com **cache** e **matrix**.
- [ ] Entendo a diferença entre **CI** (validação) e **CD** (publicação) e sei consultar os logs na aba **Actions**.

---

## 📚 Referências

- [GitHub Docs: Compreendendo o GitHub Actions](https://docs.github.com/pt/actions/about-github-actions/understanding-github-actions)
- [GitHub Docs: Sintaxe de fluxo de trabalho para o GitHub Actions](https://docs.github.com/pt/actions/writing-workflows/workflow-syntax-for-github-actions)
- [GitHub Docs: Usando segredos no GitHub Actions](https://docs.github.com/pt/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions)
- [GitHub Docs: Armazenando dados de fluxo de trabalho como artefatos](https://docs.github.com/pt/actions/writing-workflows/choosing-what-your-workflow-does/storing-and-sharing-data-from-a-workflow)

---

[⬅️ Anterior: 07. GitHub Flavored Markdown](../conceitos/07-github-flavored-markdown.md) | [📚 Índice](./README.md) | [Próximo: 02. GitHub Pages ➡️](02-pages.md)
