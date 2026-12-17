# 03. GitHub Projects

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Recursos](./README.md)

Em um repositório ativo, o trabalho se espalha entre dezenas de **Issues** e **Pull Requests**. Com o tempo, fica difícil enxergar rapidamente o que está parado, o que está em andamento e o que já foi entregue.

O **GitHub Projects** resolve esse problema oferecendo um painel nativo de **gestão ágil** que reúne Issues e Pull Requests — inclusive de múltiplos repositórios — em quadros Kanban, tabelas e cronogramas. O controle de quem pode visualizar ou editar cada projeto é gerenciado em conjunto com as equipes em [GitHub Organizations](./04-github-organizations.md).

---

## 1. Layouts: Os Três Jeitos de Visualizar o Trabalho

Um mesmo projeto pode ser visualizado em três layouts diferentes sem duplicar nenhum dado:

| Layout | Para que serve |
| :--- | :--- |
| **Table (Tabela)** | Visão estilo planilha em linhas e colunas — excelente para filtrar, ordenar, agrupar e editar campos em massa. |
| **Board (Quadro Kanban)** | Cartões organizados em colunas de status que avançam conforme o progresso da tarefa. |
| **Roadmap (Linha do tempo)** | Visão em calendário com datas de início e término — ideal para planejar entregas, sprints e marcos. |

### Exemplo de Fluxo em um Quadro Kanban

```mermaid
flowchart LR
    subgraph Backlog["Backlog"]
        T1["#15 Configurar banco de dados<br/>Prioridade: Baixa"]
    end
    subgraph Todo["To-do"]
        T2["#12 Implementar autenticação<br/>Prioridade: Alta"]
    end
    subgraph InProgress["In Progress"]
        T3["#18 Desenvolver API REST<br/>Prioridade: Alta"]
        T4["#21 Criar tela inicial<br/>Prioridade: Média"]
    end
    subgraph Review["Review"]
        T5["#24 Documentar endpoints<br/>PR aberta"]
    end
    subgraph Done["Done"]
        T6["#01 Configurar repositório"]
    end

    Backlog --> Todo --> InProgress --> Review --> Done
```

---

## 2. Estrutura de Colunas (Campo `Status`)

No layout **Board**, as colunas correspondem às opções do campo **Status**. Um fluxo clássico para equipes de software utiliza cinco etapas:

| Coluna | O que significa |
| :--- | :--- |
| **Backlog** | Ideias e demandas registradas, ainda aguardando priorização |
| **To-do** | Tarefas priorizadas e prontas para alguém puxar |
| **In Progress** | Tarefas em desenvolvimento ativo |
| **Review** | Código concluído, aguardando Code Review ou validação |
| **Done** | Trabalho revisado, mesclado e concluído |

> [!TIP]
> Todo projeto novo já nasce com as colunas **Todo**, **In Progress** e **Done**. Você pode adicionar **Backlog** e **Review** (ou renomear qualquer coluna) diretamente nas configurações do campo **Status**.

---

## 3. Campos Customizados, Views e Draft Issues

Além do campo padrão **Status**, o GitHub Projects permite adaptar o painel à rotina do time:

- **Campos Customizados (Custom Fields):** você pode criar colunas extras como **Prioridade** (*Alta / Média / Baixa*), **Iteração / Sprint** (*Sprint 01, Sprint 02*), **Datas** (*Início* e *Entrega*) e **Estimativa** (*Story Points* ou horas).
- **Views e Filtros:** um único projeto pode ter várias abas (*views*) salvas com filtros prontos — por exemplo, *"Sprint Atual"*, *"Apenas Bugs"* (`label:bug`) ou *"Minhas Tarefas"* (`assignee:@me`).
- **Draft Issues (Rascunhos):** permitem anotar ideias rapidamente direto no quadro sem precisar escolher um repositório na hora. Quando a ideia amadurecer, basta clicar em **Convert to issue** para transformá-la em uma Issue real vinculada a um repositório.

---

## 4. Integração Nativa e Automações (Workflows)

Os cartões do Projects **não são cópias** — cada cartão é a própria Issue ou Pull Request vinculada em tempo real. Qualquer alteração de título, label, assignee ou status reflete nos dois lugares.

### Como adicionar itens ao projeto

1. **Colar a URL** da Issue ou PR na linha `+ Add item` do projeto.
2. **Digitar `#`** para buscar e selecionar itens de qualquer repositório da conta/organização.
3. **Pela própria Issue/PR**, selecionando o projeto no campo **Projects** da barra lateral direita.

### Movimentação automática (*Built-in Workflows*)

Em **Projeto → `...` → Workflows**, você configura regras automáticas para manter o quadro atualizado sem trabalho manual:

- **Item closed:** quando uma Issue ou PR é fechada, o cartão move automaticamente para **Done**.
- **Pull request merged:** quando um PR é mesclado, o cartão vai para **Done**.
- **Auto-add to project:** adiciona automaticamente novas Issues/PRs de um repositório que correspondam a um filtro (ex.: todas com label `bug`).
- **Auto-archive items:** arquiva itens concluídos há muito tempo para manter o quadro limpo.

### Fluxo Completo Integrado

```mermaid
flowchart TD
    A["Issue #12 criada e adicionada ao projeto"] --> B["Status: To-do"]
    B --> C["Dev inicia a tarefa → In Progress"]
    C --> D["Pull Request aberta com Closes #12 → Review"]
    D --> E["PR aprovada e mesclada"]
    E --> F["Issue #12 fecha automaticamente → Cartão vai para Done"]
```

> [!TIP]
> Escrever `Closes #12` na descrição do Pull Request conecta todo o ciclo: ao fazer o merge, a Issue `#12` é fechada e o workflow nativo do GitHub Projects move o cartão para **Done** automaticamente.

---

## ✅ Checklist de Revisão

- [ ] Conheço os três layouts do GitHub Projects (**Table**, **Board** e **Roadmap**).
- [ ] Entendo o papel das colunas de **Status** (`Backlog`, `To-do`, `In Progress`, `Review`, `Done`).
- [ ] Sei usar **Campos Customizados**, **Views com filtros** e **Draft Issues**.
- [ ] Entendo como Issues e PRs se vinculam ao projeto e como os **Workflows integrados** movem cartões automaticamente.

---

## 📚 Referências

- [GitHub Docs: Sobre o GitHub Projects](https://docs.github.com/pt/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)
- [GitHub Docs: Personalizando uma exibição (Views e Layouts)](https://docs.github.com/pt/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-a-view)
- [GitHub Docs: Usando os fluxos de trabalho internos (Built-in Workflows)](https://docs.github.com/pt/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations)

---

[⬅️ Anterior: 02. GitHub Pages](02-pages.md) | [📚 Índice](./README.md) | [Próximo: 04. GitHub Organizations ➡️](04-github-organizations.md)
