# 05. Code Review

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Conceitos](./README.md)

Depois que o código é escrito e o Pull Request é aberto, ele ainda não está pronto para entrar na `main`. Antes, outra pessoa da equipe precisa analisar o que foi feito. Esse processo é chamado de **Code Review** (revisão de código).

No GitHub, a revisão acontece dentro do próprio Pull Request: quem revisa lê as alterações, comenta, sugere melhorias e registra um parecer formal. Em repositórios configurados com regras de proteção de branch (como **Branch Protection Rules** e **Repository Rulesets**, que veremos em detalhes em [GitHub Organizations](../recursos/04-github-organizations.md)), o merge pode exigir um número mínimo de aprovações antes de ser liberado.

---

## 1. A Cultura de Revisão de Código

Revisar código não é "caçar erros da pessoa". É uma prática coletiva com três objetivos principais:

| Objetivo | O que significa na prática |
| :--- | :--- |
| **Qualidade técnica** | Garantir que o código está legível, funciona corretamente e segue os padrões do projeto |
| **Segurança** | Identificar falhas, como credenciais expostas ou entradas sem validação, antes de irem à produção |
| **Aprendizado mútuo** | Quem revisa aprende com a abordagem do colega, e quem é revisado evolui com o feedback |

> [!IMPORTANT]
> A revisão é sobre o **código**, nunca sobre a **pessoa**. Em vez de *"você fez isso errado"*, prefira *"esse trecho pode gerar um erro quando a lista vier vazia"*.

---

## 2. Ciclo de Vida de um Code Review

```mermaid
flowchart LR
    A["Pull Request Aberto"] --> B["Revisão Técnica<br/>(Files changed)"]
    B --> C{"Parecer do Revisor"}
    C -- "Request changes" --> D["Autor ajusta código<br/>e marca Resolve conversation"]
    D --> B
    C -- "Comment" --> B
    C -- "Approve" --> E["Merge Liberado"]
```

---

## 3. Tipos de Revisão no GitHub

Ao concluir a análise na aba **Files changed → Review changes**, o GitHub oferece três tipos de parecer:

| Tipo | Quando usar | Efeito no Pull Request |
| :--- | :--- | :--- |
| **Approve** | O código está pronto e pode ser mesclado | Conta como aprovação para as regras de proteção da branch |
| **Request changes** | Existe um problema ou ajuste obrigatório antes do merge | Bloqueia o merge (em branches protegidas) até o autor corrigir e o revisor aprovar |
| **Comment** | Observações gerais ou dúvidas, sem aprovar nem bloquear | Registra comentários sem alterar o status de aprovação |

---

## 4. Comentários em Linha, Sugestões e `Resolve conversation`

Na aba **Files changed**, ao passar o mouse sobre o número de uma linha, aparece um botão **`+`** para comentar exatamente naquele trecho (também é possível arrastar e selecionar várias linhas).

### Sugestões de código (`suggestion`)

Quando o ajuste é pequeno e direto, você pode **sugerir o código pronto** clicando no ícone `±` ou usando um bloco com a tag `suggestion`:

````markdown
```suggestion
total = sum(precos) / len(precos) if precos else 0
```
````

O autor vê a comparação entre antes e depois e pode aplicar a alteração com um clique em **Commit suggestion**, gerando o commit automaticamente.

> [!TIP]
> Para aceitar várias sugestões de uma só vez sem poluir o histórico, clique em **Add suggestion to batch** em cada sugestão e finalize em **Commit suggestions** — tudo entra em um único commit.

### `Resolve conversation`

Cada fio de comentário possui um botão **Resolve conversation**. Assim que o ponto levantado for corrigido ou esclarecido, marque a conversa como resolvida para manter o PR organizado e deixar claro o que ainda está pendente. Alguns repositórios exigem que todas as conversas estejam resolvidas antes do merge.

---

## 5. Atribuição Automática com `CODEOWNERS`

Em equipes maiores, como saber quem deve revisar alterações em cada parte do projeto? O GitHub resolve isso com o arquivo **`.github/CODEOWNERS`**, que associa caminhos de diretórios ou arquivos a pessoas ou equipes responsáveis:

```text
# Qualquer alteração na pasta de documentação solicita revisão da equipe de docs
/docs/          @organizacao/time-docs

# Alterações no backend solicitam revisão da equipe de API
/src/api/       @organizacao/time-backend
```

Sempre que um PR alterar arquivos cobertos por essas regras, o GitHub solicita automaticamente a revisão dos respectivos responsáveis.

---

## 6. Boas Práticas e Etiqueta Profissional

### Para quem revisa

- Leia primeiro a descrição do PR e a Issue vinculada para entender o contexto.
- Seja **específico**: aponte a linha, explique o motivo e, sempre que possível, sugira uma alternativa.
- Faça **perguntas** quando tiver dúvida (*"O que acontece se o usuário não existir?"*).
- Reconheça o que ficou bem feito — elogiar uma boa solução fortalece a cultura da equipe.
- Diferencie o que **bloqueia o merge** do que é apenas uma sugestão opcional (ex.: prefixo `nit:` para detalhes menores de estilo).
- Revise em um prazo razoável: um PR parado bloqueia a entrega do time.

### Para quem recebe a revisão

- Mantenha o PR **pequeno e focado**: revisar 100 linhas bem organizadas é muito mais eficaz do que revisar 1.000 linhas misturadas.
- Descreva claramente o que mudou, por quê e como testar.
- Não leve comentários para o lado pessoal — o objetivo é melhorar o produto.
- Responda a todos os comentários, seja aplicando a mudança ou explicando sua decisão técnica.

### Comparando comunicações

| Menos adequado | Mais adequado |
| :--- | :--- |
| "Isso está horrível." | "Esse bloco ficou longo. Que tal separar em duas funções menores?" |
| "Por que fez assim?" | "Qual foi o motivo de usar um laço aqui? Pensei que uma list comprehension deixaria mais legível." |
| "Errado." | "Acho que esse cálculo falha quando o valor é zero. Pode conferir?" |

---

## 7. Exemplo Prático

Imagine que um colega abriu um Pull Request com a seguinte função em Python:

```python
def media(precos):
    return sum(precos) / len(precos)
```

1. Na aba **Files changed**, clique no **`+`** ao lado da linha do `return`.
2. Escreva o feedback com clareza e inclua uma sugestão pronta:

````markdown
Se a lista vier vazia, essa linha gera um erro `ZeroDivisionError`.
Uma possibilidade para tratar esse caso:

```suggestion
    return sum(precos) / len(precos) if precos else 0
```
````

3. Clique em **Start a review** e finalize em **Review changes → Request changes**.
4. A pessoa autora aplica a mudança com **Commit suggestion** e marca **Resolve conversation**.
5. Você confere a atualização e finaliza com **Approve**.

---

## ✅ Checklist de Revisão

- [ ] Entendo a diferença entre os pareceres **Approve**, **Request changes** e **Comment**.
- [ ] Sei criar comentários em linha e usar blocos `suggestion` para propor correções rápidas.
- [ ] Sei utilizar **Resolve conversation** para controlar pendências do PR.
- [ ] Entendo o papel do arquivo `CODEOWNERS` na solicitação automática de revisores.
- [ ] Adoto uma comunicação objetiva, respeitosa e focada no código (e não na pessoa).

---

## 📚 Referências

- [GitHub Docs: Sobre revisões de pull request](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
- [GitHub Docs: Revisando alterações propostas em uma pull request](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request)
- [GitHub Docs: Incorporando feedback na sua pull request](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/incorporating-feedback-in-your-pull-request)
- [GitHub Docs: Sobre proprietários de código (CODEOWNERS)](https://docs.github.com/pt/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)

---

[⬅️ Anterior: 04. Fork](04-fork.md) | [📚 Índice](./README.md) | [Próximo: 06. Estratégias de Versionamento ➡️](06-estrategias-versionamento.md)
