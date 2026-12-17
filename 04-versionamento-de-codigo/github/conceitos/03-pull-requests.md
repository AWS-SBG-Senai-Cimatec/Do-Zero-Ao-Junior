# 03. Pull Requests (PR)

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Conceitos](./README.md)

Se você já trabalhou em equipe, sabe que em algum momento todo mundo precisa juntar as peças para ver o resultado final. No desenvolvimento de software, o mecanismo que faz isso com segurança, rastreabilidade e revisão no **GitHub** chama-se **Pull Request (PR)**.

---

## 1. O que é um Pull Request?

Imagine que o projeto principal da sua equipe é um **Sistema de Login** publicado (na branch principal, como a `main`).

Você precisa adicionar uma nova função de recuperação de conta. Em vez de alterar diretamente o código oficial — o que seria arriscado caso algo quebre —, você:

1. Cria uma ramificação isolada a partir da `main` (uma **branch de funcionalidade**, ex.: `feature/recuperacao-de-conta`).
2. Escreve e testa o código da funcionalidade nessa branch, registrando suas alterações em **commits**.
3. Levanta a mão e avisa a equipe: *"Pessoal, implementei a recuperação de conta. Podem revisar para ver se está tudo certo antes de integrar ao código oficial?"*

Essa **"levantada de mão"** é o **Pull Request**!

> [!NOTE]
> **Em resumo:** Um **Pull Request (PR)** é uma solicitação formal para **mesclar (merge)** as alterações de uma branch de origem (*compare*) em uma branch de destino (*base*), abrindo um espaço dedicado para revisão de código, discussões e verificações automatizadas.

---

## 2. Anatomia de um Pull Request

Ao abrir um PR no GitHub, a plataforma cria uma tela de supervisão organizada em três pilares:

### Base Branch vs. Compare Branch

Para o GitHub saber o que integrar e onde integrar, você define duas branches:

- **Base branch (destino):** a branch oficial que receberá as mudanças (geralmente `main`).
- **Compare branch (origem):** a sua branch de trabalho com as novidades (ex.: `feature/recuperacao-de-conta`).

```mermaid
flowchart LR
    C["Compare Branch<br/>feature/recuperacao-de-conta"] -- "Pull Request (Merge)" --> B["Base Branch<br/>main"]
```

### Histórico de Commits e Visualizador de Diffs

- **Commits:** lista em ordem cronológica cada commit enviado na sua branch.
- **Files changed (Diff):** mostra exatamente o que mudou linha por linha:
  - **Linhas verdes (`+`):** código adicionado.
  - **Linhas vermelhas (`-`):** código removido ou substituído.

### 🧠 Quiz Rápido

**Cenário:** Você criou a branch `fix/corrigir-header` a partir da `main`, fez as correções necessárias e agora quer integrar de volta na `main`.

1. Qual deve ser a **Base branch** do PR?
2. Qual deve ser a **Compare branch** do PR?

<details>
<summary>Ver resposta</summary>

1. **Base branch:** `main` (é a branch de destino onde o projeto oficial vive).
2. **Compare branch:** `fix/corrigir-header` (é a branch que traz as novas alterações).

</details>

---

## 3. Draft Pull Requests, Status Checks e PR Templates

No dia a dia profissional, alguns recursos tornam o fluxo de PR ainda mais seguro e organizado:

- **Draft Pull Request (PR em rascunho):** permite abrir o PR enquanto a tarefa ainda está em andamento para pedir feedback antecipado ou rodar testes de CI, sinalizando claramente que **ainda não está pronto para merge**. Quando terminar, basta clicar em **Ready for review**.
- **Status Checks (CI):** verificações automáticas executadas pelo GitHub Actions (testes unitários, linter, build) que aparecem no rodapé do PR. Se o repositório tiver regras de proteção, o botão de merge só é liberado quando todas as verificações passam (✅).
- **PR Templates (`.github/pull_request_template.md`):** arquivo Markdown opcional na pasta `.github/` que preenche automaticamente a descrição de todo novo PR com seções padrão (resumo das alterações, Issue vinculada, checklist de testes).

> [!TIP]
> Abrir um **Draft PR** cedo ajuda a alinhar decisões técnicas com a equipe antes de escrever centenas de linhas na direção errada.

---

## 4. Fechando Issues Automaticamente com Palavras-Chave

Você não precisa fechar manualmente a Issue correspondente depois que o PR for aprovado. Basta incluir uma palavra-chave seguida de `#` e o número da Issue na descrição do PR:

```markdown
Este PR corrige a validação de e-mail e ajusta o layout do botão de envio.

Closes #123
Fixes #45
```

Assim que o PR for **mesclado** na branch padrão, o GitHub fecha automaticamente as Issues `#123` e `#45`.

Palavras-chave aceitas pelo GitHub:
- `close`, `closes`, `closed`
- `fix`, `fixes`, `fixed`
- `resolve`, `resolves`, `resolved`

---

## 5. Estratégias de Merge no GitHub

Quando o PR está aprovado e pronto para entrar na branch de destino, o GitHub oferece três opções de merge (conforme habilitado nas configurações do repositório):

| Estratégia | Como funciona no histórico | Quando usar |
| :--- | :--- | :--- |
| **Create a merge commit** | Mantém todos os commits da branch e cria um novo commit de merge unindo as duas histórias | Quando o time quer preservar o histórico detalhado de cada commit e o registro exato de quando a branch foi integrada |
| **Squash and merge** | Junta todos os commits do PR em **um único commit** limpo na branch base | Muito popular em times ágeis: mantém a `main` limpa (1 PR = 1 commit), mesmo que a branch tenha tido commits de ajuste |
| **Rebase and merge** | Reaplica os commits do PR um a um no topo da branch base, sem criar commit de merge | Quando o time prefere um histórico estritamente linear e já mantém commits bem organizados na branch |

> [!IMPORTANT]
> Após o merge, apague a branch temporária no GitHub (botão **Delete branch**) para evitar acúmulo de branches antigas no repositório.

---

## ✅ Checklist de Revisão

Antes de clicar em **Create pull request**, verifique:

- [ ] Escolhi corretamente a **Base branch** (destino) e a **Compare branch** (origem).
- [ ] O título é claro e resume bem a alteração (ex.: *"Adiciona validação de CPF na tela de cadastro"*).
- [ ] A descrição explica **o que** mudou e **por quê**, e vincula a Issue com `Closes #numero`.
- [ ] Revisei meu próprio *diff* para garantir que não deixei arquivos desnecessários, `console.log` ou dados sensíveis.
- [ ] Todas as verificações automáticas (Status Checks / testes) passaram.

---

## 📚 Referências

- [GitHub Docs: Sobre pull requests](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- [GitHub Docs: Sobre métodos de merge no GitHub](https://docs.github.com/pt/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github)
- [GitHub Docs: Criando um modelo de pull request](https://docs.github.com/pt/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)

---

[⬅️ Anterior: 02. GitHub Issues](02-issues.md) | [📚 Índice](./README.md) | [Próximo: 04. Fork ➡️](04-fork.md)
