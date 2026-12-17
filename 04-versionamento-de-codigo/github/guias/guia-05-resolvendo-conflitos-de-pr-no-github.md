# Guia 05: Resolvendo Conflitos de PR no GitHub

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Guias Práticos](./README.md)

## 🎯 Cenário, Objetivos e Pré-requisitos

### Cenário

Você abriu um Pull Request a partir da sua branch `feat/tela-login` e, em vez do botão verde de merge, o GitHub exibe o aviso:

> **This branch has conflicts that must be resolved**

Isso acontece quando você e outra pessoa alteraram **as mesmas linhas** do mesmo arquivo (ou um arquivo foi renomeado/removido enquanto você o editava), e o Git não consegue decidir sozinho qual versão manter. Não é um erro grave: é uma rotina normal do trabalho em equipe.

### Objetivos

Ao final deste guia, você será capaz de:

- Entender visualmente o que causa um conflito em um Pull Request.
- Resolver conflitos simples diretamente pela interface web do GitHub.
- Resolver conflitos completos pelo terminal usando `git merge main` ou `git rebase main`.
- Ler corretamente os marcadores `<<<<<<< HEAD` tanto no `merge` quanto no `rebase` (sem cair na armadilha da inversão de `HEAD`).
- Enviar a branch atualizada com segurança usando `git push` ou `git push --force-with-lease`.

### Pré-requisitos

- Familiaridade com o fluxo de PRs ([Guia 03: Fluxo em Equipe — GitHub Flow na Prática](./guia-03-fluxo-em-equipe-github-flow-na-pratica.md)).
- Conhecimento conceitual de [Merge vs Rebase](../../git/conceitos/07-estrategias-de-integracao-merge-vs-rebase.md) e prática básica com [Conflitos de Merge](../../git/guias/guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md).

---

## 🗺️ Visão Geral do Fluxo

Veja como o conflito surge quando a `main` avança alterando a mesma linha que sua branch:

```mermaid
gitGraph
    commit id: "base"
    branch feat/tela-login
    checkout main
    commit id: "colega altera linha 10"
    checkout feat/tela-login
    commit id: "você altera linha 10"
    checkout main
    merge feat/tela-login id: "CONFLITO" type: REVERSE
```

Ao resolver pelo terminal, o caminho final do `push` depende da estratégia escolhida (`merge` ou `rebase`):

```mermaid
flowchart TD
    A["PR com conflito"] --> B["Atualizar a main local (git pull)"]
    B --> C{"Qual estratégia usar?"}
    C -- "git merge main" --> M1["Resolver marcadores no editor"]
    M1 --> M2["git add e git commit"]
    M2 --> M3["git push"]
    M3 --> Z["PR liberado para merge"]
    C -- "git rebase main" --> R1["Resolver marcadores no editor"]
    R1 --> R2["git add e git rebase --continue"]
    R2 --> R3["git push --force-with-lease"]
    R3 --> Z
```

---

## 🛠️ Passo a Passo Prático

### Abordagem A: Interface Web do GitHub (conflitos simples)

Indicada quando há poucos conflitos em arquivos de texto simples e você não precisa rodar testes localmente para validar o ajuste.

1. Na página do Pull Request, clique em **Resolve conflicts**.
2. O GitHub abrirá um editor mostrando os marcadores de conflito (`<<<<<<<`, `=======`, `>>>>>>>`).
3. Edite o trecho mantendo apenas o código final desejado e **apague todas as linhas de marcadores**.
4. Clique em **Mark as resolved** em cada arquivo.
5. Quando todos os arquivos estiverem resolvidos, clique em **Commit merge**.

> [!NOTE]
> O botão **Resolve conflicts** fica disponível apenas para conflitos simples em arquivos de texto. Em conflitos com arquivos binários, renomeações ou quando você precisa rodar a suíte de testes antes de commitar, use a **Abordagem Terminal**.

---

### Abordagem B: Terminal (fluxo profissional completo)

Resolver no terminal permite usar seu editor de código (como o VS Code), inspecionar todo o contexto do projeto e rodar testes antes de atualizar o PR.

#### 1. Atualize a `main` local

```bash
git switch main
git pull origin main
```

#### 2. Vá para a branch do PR e traga as mudanças da `main`

Escolha **apenas uma** das opções abaixo conforme o padrão da sua equipe:

```bash
git switch feat/tela-login

# Opção 1: merge (mais segura para iniciantes; preserva histórico com commit de merge)
git merge main

# Opção 2: rebase (histórico linear; reaplica seus commits sobre a main)
git rebase main
```

O Git pausará a operação e listará os arquivos em conflito. Para conferir exatamente quais precisam de atenção:

```bash
git status
```

---

#### 3. Entenda os marcadores e resolva no editor

Abra os arquivos listados como `both modified`. Os três marcadores significam:

| Marcador | Significado |
| --- | --- |
| `<<<<<<<` | Início do conflito — mostra a versão apontada por `HEAD` |
| `=======` | Separador entre as duas versões concorrentes |
| `>>>>>>>` | Fim do conflito — mostra a versão que está sendo aplicada |

**Atenção redobrada:** o que aparece em `HEAD` muda dependendo de você ter usado `merge` ou `rebase`!

**Caso 1 — Durante `git merge main`:**

```text
<<<<<<< HEAD
conteúdo da SUA branch (feat/tela-login)
=======
conteúdo que veio da main
>>>>>>> main
```

**Caso 2 — Durante `git rebase main` (os lados se invertem!):**

```text
<<<<<<< HEAD
conteúdo da main (a base sobre a qual seus commits estão sendo reaplicados)
=======
conteúdo do SEU commit na feat/tela-login
>>>>>>> a1b2c3d (feat: ajusta titulo da tela de login)
```

> [!IMPORTANT]
> Durante um `rebase`, `HEAD` passa a apontar temporariamente para a `main`, e o seu commit fica **abaixo** de `=======`. Leia o conteúdo com calma antes de clicar em qualquer atalho do editor!

Decida qual versão manter (a de cima, a de baixo ou uma combinação das duas), **remova os três marcadores** (`<<<<<<<`, `=======`, `>>>>>>>`) e salve o arquivo.

> [!TIP]
> No VS Code, os botões **Accept Current Change**, **Accept Incoming Change** e **Accept Both Changes** aparecem logo acima de cada bloco em conflito, facilitando a escolha e removendo os marcadores automaticamente.

---

#### 4. Marque como resolvido e conclua a operação

Adicione os arquivos resolvidos ao *staging*:

```bash
git add caminho/do/arquivo
```

Agora finalize conforme a estratégia escolhida no passo 2:

```bash
# Se você usou git merge main:
git commit

# Se você usou git rebase main:
git rebase --continue
```

Se houver conflitos em mais de um commit durante o `rebase`, repita os passos 3 e 4 até o Git concluir. Se quiser cancelar tudo e voltar ao estado anterior, execute `git merge --abort` ou `git rebase --abort`.

---

#### 5. Envie a branch atualizada para o GitHub

O comando de `push` depende diretamente da estratégia que você usou:

```bash
# Se você usou git merge main (push comum):
git push origin feat/tela-login

# Se você usou git rebase main (reescreveu o histórico local):
git push --force-with-lease origin feat/tela-login
```

> [!WARNING]
> **Nunca use `git push --force` indiscriminadamente** e jamais faça force push na `main` ou em branches compartilhadas com outras pessoas. Sempre prefira `--force-with-lease`: ele verifica antes se ninguém enviou commits novos na branch remota desde a sua última busca, evitando apagar o trabalho de um colega por acidente.

---

#### 6. Confirme a liberação do PR

Volte à página do Pull Request no GitHub:

1. O aviso de conflito desaparecerá automaticamente.
2. Aguarde os *status checks* (testes/CI) rodarem novamente sobre o código atualizado.
3. Com as aprovações em dia, o PR estará pronto para merge.

---

### Rebase ou Merge: qual escolher?

| Critério | `git merge main` | `git rebase main` |
| --- | --- | --- |
| **Histórico** | Preserva o histórico real com um commit de merge | Linear e limpo, sem commits extras de merge |
| **Push depois** | `git push` comum | Exige `git push --force-with-lease` |
| **Risco** | Menor (não reescreve commits existentes) | Maior (reescreve hashes de commits) |
| **Recomendado quando** | Branch compartilhada ou você está começando | Branch individual e equipe prefere histórico linear |

---

### Exemplo prático completo (usando `rebase`)

Imagine que você alterou o título do `README.md` na branch `feat/tela-login`, enquanto uma colega alterou a mesma linha na `main` e já fez merge:

```bash
git switch main
git pull origin main
git switch feat/tela-login
git rebase main

# Abra o README.md no editor, resolva o conflito, remova os marcadores e salve
git add README.md
git rebase --continue
git push --force-with-lease origin feat/tela-login
```

---

## 🧯 Resolução de Problemas Comuns

| Problema | Causa Provável | Como Resolver |
| --- | --- | --- |
| Botão **Resolve conflicts** está desabilitado no GitHub | Conflito envolve arquivos binários, renomeação/exclusão ou excede o limite do editor web. | Resolva localmente usando a **Abordagem Terminal** descrita neste guia. |
| Código quebrou após resolver o conflito | Um marcador `<<<<<<<`, `=======` ou `>>>>>>>` ficou esquecido no arquivo. | Busque por `<<<<<<<` no projeto, remova o marcador restante, teste e faça um novo commit. |
| `git push` rejeitado após `git rebase main` | O rebase alterou os hashes dos commits e o remoto divergiu. | Use `git push --force-with-lease origin feat/tela-login` (apenas em branches suas). |
| Perdi o controle no meio de um rebase cheio de conflitos | Vários commits consecutivos tocaram as mesmas linhas. | Volte ao estado seguro com `git rebase --abort` e considere resolver com `git merge main`, que resolve tudo de uma única vez. |
| `--force-with-lease` foi recusado (`stale info`) | Alguém enviou commits novos para a branch remota enquanto você fazia o rebase. | Rode `git fetch origin` e inspecione os commits remotos antes de sobrescrever qualquer coisa. |

---

## ✅ Checklist de Conclusão

- [ ] Entendi por que conflitos acontecem em Pull Requests.
- [ ] Sei quando usar a resolução pela interface web e quando ir para o terminal.
- [ ] Sei diferenciar o que `HEAD` representa em `git merge main` versus `git rebase main`.
- [ ] Removi todos os marcadores (`<<<<<<<`, `=======`, `>>>>>>>`) e testei o projeto após resolver.
- [ ] Usei `git push` (após `merge`) ou `git push --force-with-lease` (após `rebase`) com segurança.
- [ ] Verifiquei que o aviso de conflito desapareceu e que os checks do PR passaram novamente.

---

## 📚 Referências

- [GitHub Docs — Resolvendo um conflito de merge no GitHub](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github)
- [GitHub Docs — Resolvendo um conflito de merge usando a linha de comando](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line)
- [Git Documentation — `git rebase`](https://git-scm.com/docs/git-rebase)
- [Git Documentation — `git push` (`--force-with-lease`)](https://git-scm.com/docs/git-push)

---

[⬅️ Anterior: Guia 04 — Perfil e README de Destaque](./guia-04-criando-um-perfil-e-readme-de-destaque.md) | [📚 Índice de Guias](./README.md) | [Próximo: Voltar ao Módulo 04 ➡️](../../README.md)
