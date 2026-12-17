# 02. GitHub Issues

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Conceitos](./README.md)

**Issues** são registros estruturados usados para planejar, acompanhar e discutir o trabalho de um repositório. Em vez de decisões importantes ficarem perdidas em mensagens de chat ou e-mails, as Issues mantêm todo o contexto centralizado ao lado do código.

Uma Issue pode representar:

- um **bug** que precisa ser investigado e corrigido;
- uma **solicitação de recurso** (*feature request*);
- uma **melhoria técnica**, tarefa de documentação ou débito técnico.

---

## 1. Ciclo de Vida de uma Issue

No dia a dia de uma equipe, uma Issue costuma seguir um fluxo bem definido até ser resolvida:

```mermaid
flowchart LR
    A["Issue Aberta<br/>(Relato ou Demanda)"] --> B["Triagem<br/>(Labels, Milestone e Assignee)"]
    B --> C["Em Desenvolvimento<br/>(Branch + Commits)"]
    C --> D["Pull Request<br/>(Closes #N)"]
    D --> E["Merge Aprovado"]
    E --> F["Issue Fechada<br/>Automaticamente"]
```

---

## 2. Como Escrever uma Boa Issue

Uma Issue bem escrita economiza horas de ida e volta entre quem reporta e quem vai resolver o problema.

- **Título:** curto, específico e direto ao ponto. Evite títulos vagos como *"Não funciona"*. Prefira algo como `"[Bug] O botão de login não responde após preencher os campos"`.
- **Descrição para bugs:** inclua comportamento atual, comportamento esperado, passos para reproduzir, contexto (versão, sistema operacional, navegador) e evidências (mensagens de erro, logs ou capturas de tela).
- **Descrição para novos recursos:** explique qual problema do usuário a mudança resolve e qual resultado é esperado — você não precisa entregar a solução técnica pronta.

### Exemplo prático de relato de bug

```markdown
**Título:** [Bug] A busca não mostra resultados com letras maiúsculas

## Comportamento atual
Ao digitar um nome com letras maiúsculas no campo de busca, a lista de resultados aparece vazia.

## Comportamento esperado
A busca deve ignorar diferenças entre maiúsculas e minúsculas (case-insensitive) e exibir os itens correspondentes.

## Passos para reproduzir
1. Abrir a página inicial de busca.
2. Digitar `PRODUTO` em letras maiúsculas.
3. Pressionar Enter para confirmar a busca.

## Contexto
- Versão da aplicação: `v1.2.0`
- Navegador: Chrome 130 (Windows 11)

## Evidências
(Anexar captura de tela ou mensagem de erro do console, se houver.)
```

> [!WARNING]
> Nunca cole senhas, tokens, dados pessoais de clientes ou variáveis sensíveis em descrições de Issues, logs ou capturas de tela.

---

## 3. Organização: Labels, Milestones e Assignees

Para evitar que dezenas de Issues virem uma lista caótica, o GitHub oferece três recursos principais de organização na barra lateral de cada Issue:

| Recurso | Para que serve | Exemplos |
| :--- | :--- | :--- |
| **Labels** (Etiquetas) | Classificam e facilitam filtros por tipo, área ou prioridade | `bug`, `enhancement`, `documentation`, `good first issue`, `help wanted` |
| **Milestones** (Marcos) | Agrupam Issues ligadas a uma entrega, sprint ou versão específica | `v1.0.0`, `Sprint 04`, `MVP` |
| **Assignees** (Responsáveis) | Indicam quem está trabalhando ativamente naquela demanda | `@dev-backend`, `@dev-frontend` |

> [!TIP]
> Uma mesma Issue pode receber várias **Labels** e mais de um **Assignee**, mas pertence a no máximo um **Milestone**.

---

## 4. Menções, Referências e Vínculo com Pull Requests

O GitHub cria conexões automáticas entre pessoas, Issues e Pull Requests usando símbolos simples em qualquer descrição ou comentário:

- **Menção a pessoas ou equipes:** `@usuario` ou `@organizacao/equipe` envia uma notificação direta.
- **Referência cruzada:** `#42` cria um link clicável para a Issue ou PR número 42 (e registra uma menção na linha do tempo dela).
- **Fechamento automático via Pull Request:** escrever `Closes #42`, `Fixes #42` ou `Resolves #42` na descrição de um Pull Request vincula os dois itens e **fecha a Issue automaticamente** assim que o PR for mesclado na branch padrão.

---

## 5. Issue Templates e Integração com Projects

### Issue Templates (`.github/ISSUE_TEMPLATE/`)

Em repositórios profissionais, você pode criar modelos prontos dentro da pasta `.github/ISSUE_TEMPLATE/` (em Markdown ou formulários YAML). Assim, sempre que alguém clicar em **New Issue**, o GitHub apresenta opções guiadas — como *Bug Report* e *Feature Request* — garantindo que ninguém esqueça informações essenciais.

### Integração com GitHub Projects

Cada Issue pode ser adicionada diretamente a um painel do **GitHub Projects**, onde aparece como cartão em um quadro Kanban, tabela ou cronograma. Quando a Issue é fechada, o cartão pode se mover automaticamente para a coluna **Done**. Veja mais detalhes em [GitHub Projects](../recursos/03-github-projects.md).

---

## 6. Issues vs. Discussions

Muitos repositórios também ativam a aba **Discussions**. Saber quando usar cada uma mantém o backlog limpo:

| Critério | GitHub Issues | GitHub Discussions |
| :--- | :--- | :--- |
| **Objetivo principal** | Tarefas acionáveis com início, meio e fim (bugs, features, melhorias) | Conversas abertas, dúvidas (Q&A), anúncios e ideias em estágio inicial |
| **Ciclo de vida** | Aberta → Fechada (resolvida ou descartada) | Permanece aberta para a comunidade; permite marcar uma resposta como aceita |
| **Vínculo direto com PRs** | Sim (`Closes #N`) | Não (pode ser convertida em Issue depois, se virar tarefa concreta) |

---

## ✅ Checklist de Revisão

- [ ] Pesquisei antes no repositório para confirmar que não existe uma Issue duplicada.
- [ ] Escrevi um título claro e específico que resume o problema ou demanda.
- [ ] Incluí passos de reprodução, comportamento esperado e contexto (no caso de bugs).
- [ ] Apliquei as **Labels**, **Milestone** e **Assignee** conforme as regras do repositório.
- [ ] Verifiquei se nenhuma informação sensível (senhas, tokens, dados pessoais) foi exposta.

---

## 📚 Referências

- [GitHub Docs: Sobre issues](https://docs.github.com/pt/issues/tracking-your-work-with-issues/about-issues)
- [GitHub Docs: Vinculando uma pull request a uma issue](https://docs.github.com/pt/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
- [GitHub Docs: Configurando modelos de issue para seu repositório](https://docs.github.com/pt/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
- [GitHub Docs: Sobre GitHub Discussions](https://docs.github.com/pt/discussions/quickstart)

---

[⬅️ Anterior: 01. Repositórios](01-repositories.md) | [📚 Índice](./README.md) | [Próximo: 03. Pull Requests ➡️](03-pull-requests.md)
