# Guia 03: Fluxo em Equipe — GitHub Flow na Prática

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Guias Práticos](./README.md)

## 🎯 Cenário, Objetivos e Pré-requisitos

### Cenário

Você entrou em uma equipe de desenvolvimento e recebeu sua primeira tarefa no quadro do projeto: a **Issue `#15 — Corrigir validação do formulário`**. Várias pessoas estão mexendo no mesmo repositório ao mesmo tempo, e a branch `main` precisa permanecer sempre estável e pronta para deploy. Para trabalhar em paralelo sem quebrar o código dos colegas, o time adota o **GitHub Flow**.

### Objetivos

Ao final deste guia, você será capaz de:

- Entender e executar as **9 etapas** do GitHub Flow do início ao fim.
- Criar branches padronizadas e commits semânticos coerentes com a tarefa.
- Abrir Pull Requests claros, vinculados à Issue com `Closes #15`.
- Responder a comentários de Code Review na mesma branch.
- Escolher corretamente entre as **3 estratégias de merge** do GitHub e limpar o ambiente após a integração.

### Pré-requisitos

- Acesso de escrita a um repositório no GitHub (clonado localmente via SSH — veja o [Guia 01](./guia-01-configurando-chave-ssh-do-zero.md)).
- Conhecimento conceitual de [Issues](../conceitos/02-issues.md), [Pull Requests](../conceitos/03-pull-requests.md), [Code Review](../conceitos/05-code-review.md) e [Estratégias de Versionamento](../conceitos/06-estrategias-versionamento.md).
- Noções de [Conventional Commits](../../git/conceitos/05-anatomia-de-um-commit-e-conventional-commits.md).

---

## 🗺️ Visão Geral do Fluxo

O **GitHub Flow** é um fluxo de trabalho enxuto baseado em branches de curta duração. Cada tarefa nasce em uma branch criada a partir da `main`, passa por revisão em um Pull Request e volta para a `main` somente depois de aprovada.

```mermaid
flowchart LR
    I["1. Issue"] --> B["2. Criar Branch"]
    B --> C["3. Alterações"]
    C --> D["4. Commit"]
    D --> E["5. Push"]
    E --> F["6. Pull Request"]
    F --> G["7. Review e Testes"]
    G -- "Ajustes solicitados" --> C
    G -- "Aprovado" --> H["8. Merge na main"]
    H --> L["9. Limpeza da Branch"]
```

As **9 etapas** resumidas:

1. **Issue:** identificar e entender o escopo da tarefa.
2. **Branch:** criar uma branch dedicada a partir da `main` atualizada.
3. **Alterações:** implementar a correção ou funcionalidade.
4. **Commit:** registrar as mudanças com mensagens claras.
5. **Push:** enviar a branch para o repositório remoto.
6. **Pull Request:** abrir a proposta de integração vinculada à Issue.
7. **Review e testes:** responder ao feedback e garantir que os testes passem.
8. **Merge:** integrar as alterações à `main` usando a estratégia da equipe.
9. **Limpeza:** atualizar a `main` local e remover a branch já integrada.

> [!IMPORTANT]
> A branch `main` deve permanecer sempre estável. Nunca desenvolva diretamente nela — proteja-a e use branches separadas para toda alteração.

---

## 🛠️ Passo a Passo Prático

Antes de iniciar qualquer tarefa, garanta que sua `main` local está limpa e sincronizada com o remoto:

```bash
git status
git switch main
git pull origin main
```

---

### Passo 1 — Identifique a tarefa (Issue)

Leia a descrição da Issue com atenção e verifique se ninguém já está atribuído (*Assignee*) a ela:

- **Issue:** `#15 — Corrigir validação do formulário`
- **Objetivo:** impedir que o formulário seja enviado com campos obrigatórios vazios.

Atribua a Issue a você mesmo(a) para sinalizar ao time que já começou.

---

### Passo 2 — Crie uma branch padronizada

Como a Issue `#15` trata de uma **correção de bug**, usamos o prefixo `fix/` no nome da branch:

```bash
git switch -c fix/15-validacao-formulario
```

Nesse padrão:
- `fix` indica uma correção de defeito.
- `15` referencia o número da Issue.
- `validacao-formulario` resume o escopo da tarefa.

Outros prefixos comuns em equipes:

| Prefixo | Quando usar |
| --- | --- |
| `feat/` | Nova funcionalidade |
| `fix/` | Correção de bug ou comportamento inesperado |
| `docs/` | Alterações exclusivamente de documentação |
| `refactor/` | Reorganização interna de código sem alterar comportamento |
| `chore/` | Manutenção de dependências, scripts ou configurações |

---

### Passo 3 — Faça as alterações

Implemente a correção trabalhando apenas dentro de `fix/15-validacao-formulario`. Ao finalizar, revise o que mudou antes de preparar o commit:

```bash
git status
git diff
```

Verifique se não há arquivos temporários, `console.log` esquecidos ou alterações fora do escopo da Issue `#15`.

---

### Passo 4 — Registre o commit

Adicione apenas os arquivos pertinentes e crie um commit claro seguindo Conventional Commits:

```bash
git add src/validacao.js
git commit -m "fix: valida campos obrigatorios do formulario"
```

> [!TIP]
> Se todas as mudanças no diretório fizerem parte da tarefa e você já revisou com `git status`, pode usar `git add .`. Evite mensagens vagas como `ajustes`, `teste` ou `arrumei`.

---

### Passo 5 — Envie a branch para o GitHub

Envie sua branch pela primeira vez configurando o rastreamento (`-u`) com o remoto `origin`:

```bash
git push -u origin fix/15-validacao-formulario
```

Nos próximos envios nessa mesma branch, basta executar `git push`.

---

### Passo 6 — Abra um Pull Request

1. Acesse o repositório no GitHub e abra a aba **Pull requests** (ou clique no banner **Compare & pull request**).
2. Confirme que **base** é `main` e **compare** é `fix/15-validacao-formulario`.
3. Revise o diff completo na aba **Files changed**.
4. Preencha um título objetivo (ex.: `fix: valida campos obrigatorios do formulario`) e uma descrição clara:

```markdown
## Objetivo
Corrigir a validação dos campos obrigatórios do formulário de cadastro.

## Alterações realizadas
- Adicionada verificação para impedir envio quando campos obrigatórios estiverem vazios.
- Ajustadas as mensagens de erro exibidas abaixo de cada campo.

## Testes
- [x] Verificado o envio com todos os campos preenchidos.
- [x] Verificado o bloqueio de envio com campos obrigatórios vazios.

Closes #15
```

5. Selecione os revisores em **Reviewers** e clique em **Create pull request**.

> [!NOTE]
> Palavras-chave como `Closes #15`, `Fixes #15` ou `Resolves #15` vinculam automaticamente o PR à Issue e fecham a Issue assim que o PR é integrado na branch padrão.

---

### Passo 7 — Revise e ajuste (Code Review e CI)

Durante o Code Review, colegas podem deixar comentários ou solicitar mudanças, e verificações automatizadas (CI/GitHub Actions) serão executadas.

Se forem pedidos ajustes:

1. Continue na branch `fix/15-validacao-formulario`.
2. Faça as correções no código.
3. Crie novos commits e envie com `git push`.

Os novos commits aparecerão automaticamente no PR aberto. Caso a `main` tenha avançado nesse meio tempo e surgirem conflitos no PR, siga o passo a passo do [Guia 05: Resolvendo Conflitos de PR no GitHub](./guia-05-resolvendo-conflitos-de-pr-no-github.md).

---

### Passo 8 — Faça o merge na `main`

Quando todas as aprovações e verificações automatizadas estiverem verdes, o PR pode ser integrado. O GitHub oferece **3 estratégias de merge**:

| Estratégia | O que faz no histórico da `main` | Quando preferir |
| --- | --- | --- |
| **Create a merge commit** | Preserva todos os commits do PR e cria um commit extra de merge ligando os dois ramos. | Quando a equipe quer manter o histórico completo de cada commit individual do PR. |
| **Squash and merge** | Agrupa todos os commits do PR em **um único commit** limpo na `main`. | Ideal quando o PR teve vários commits pequenos de ajuste de review e a equipe quer 1 commit por PR na `main`. |
| **Rebase and merge** | Reaplica cada commit do PR diretamente no topo da `main`, sem commit de merge. | Quando a equipe mantém commits granulares muito bem organizados e quer um histórico estritamente linear. |

> [!IMPORTANT]
> Nunca faça o merge antes de obter as aprovações exigidas pela equipe e de ver todos os status checks verdes.

---

### Passo 9 — Atualize a `main` e limpe a branch

Com o PR integrado, volte para a `main`, baixe as atualizações e remova a branch já utilizada:

```bash
# Atualiza a branch principal local
git switch main
git pull origin main

# Remove a branch local já integrada
git branch -d fix/15-validacao-formulario
```

Se o repositório não deletar branches automaticamente após o merge, você pode removê-la pelo botão **Delete branch** no PR ou via terminal:

```bash
git push origin --delete fix/15-validacao-formulario
```

---

## 🧯 Resolução de Problemas Comuns

| Problema | Causa Provável | Como Resolver |
| --- | --- | --- |
| Comecei a codar na branch errada (ex.: `main`) | Esqueceu de rodar `git switch -c` antes de editar os arquivos. | Antes de fazer commit, rode `git switch -c fix/15-validacao-formulario` para levar as alterações não commitadas para a branch nova. |
| `git push` foi rejeitado (`non-fast-forward`) | A branch remota recebeu commits que você ainda não tem localmente. | Rode `git pull origin fix/15-validacao-formulario` para sincronizar antes de enviar novamente. |
| Apareceram conflitos no PR | Outro PR alterou as mesmas linhas na `main` enquanto você trabalhava. | Resolva com segurança seguindo o [Guia 05: Resolvendo Conflitos de PR no GitHub](./guia-05-resolvendo-conflitos-de-pr-no-github.md). |
| O botão de merge está bloqueado | Faltam aprovações de revisores, checks de CI falhando ou conflitos ativos. | Verifique a seção de status no final do PR para identificar qual regra de proteção ainda não foi satisfeita. |
| O PR trouxe alterações fora do escopo | A branch foi criada a partir de outra feature branch em vez da `main`. | Crie uma nova branch a partir da `main` atualizada e aplique apenas os commits da tarefa. |

---

## ✅ Checklist de Conclusão

- [ ] Li a Issue `#15` e confirmei que minha `main` local estava atualizada.
- [ ] Criei a branch `fix/15-validacao-formulario` coerente com o tipo da tarefa.
- [ ] Revisei as alterações com `git status` e `git diff` antes de commitar.
- [ ] Criei commits com mensagens claras e enviei a branch com `git push -u`.
- [ ] Abri o Pull Request com descrição objetiva e vínculo `Closes #15`.
- [ ] Respondi ao Code Review e verifiquei se todos os testes/checks passaram.
- [ ] Entendi a diferença entre **Merge commit**, **Squash and merge** e **Rebase and merge**.
- [ ] Atualizei a `main` local e limpei a branch de trabalho após o merge.

---

## 📚 Referências

- [GitHub Docs — Fluxo do GitHub (GitHub Flow)](https://docs.github.com/pt/get-started/using-github/github-flow)
- [GitHub Docs — Sobre pull requests](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- [GitHub Docs — Fazer merge de uma pull request](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/merging-a-pull-request)
- [GitHub Docs — Vincular uma pull request a um problema](https://docs.github.com/pt/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
- [Git Documentation — `git switch`](https://git-scm.com/docs/git-switch)

---

[⬅️ Anterior: Guia 02 — Contribuindo em Open Source](./guia-02-contribuindo-em-projeto-open-source-fork-e-pr.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 04 — Perfil e README de Destaque ➡️](./guia-04-criando-um-perfil-e-readme-de-destaque.md)
