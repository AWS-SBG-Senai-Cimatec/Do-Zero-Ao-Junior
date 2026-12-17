# 06. Branches e Ponteiros (HEAD)

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Conceitos](./README.md)

Em um projeto, a branch `main` guarda a versão principal e estável do código. Para criar uma funcionalidade ou corrigir um bug sem arriscar quebrar a `main`, o Git permite criar uma **branch** — uma linha de trabalho paralela que só chega à `main` quando estiver pronta e revisada.

Continuando no nosso **site de receitas da família**, a Cate cria uma branch para montar a seção de sobremesas sem mexer no livro oficial:

```bash
git switch -c feature-sobremesas   # cria a branch e entra nela
# ... adiciona receitas e faz commits ...
git switch main                    # volta para o livro oficial, sem as sobremesas pela metade
```

---

## 1. O Que É uma Branch na Prática?

Uma branch **não é uma cópia das pastas do projeto**. No Git, uma branch é simplesmente um **ponteiro móvel e leve** que aponta para o commit mais recente de uma linha de trabalho.

Fisicamente, é um arquivo de texto dentro de `.git/refs/heads/` contendo apenas o hash do commit:

```bash
cat .git/refs/heads/main
```

```text
9f2c1a7d4e8b3c5a6f0d1e2b3a4c5d6e7f8a9b0c
```

São 40 caracteres do hash SHA-1 mais uma quebra de linha: **41 bytes** no total. É por isso que criar e trocar de branch no Git é praticamente instantâneo.

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    commit id: "C"
    branch feature
    checkout feature
    commit id: "D"
    commit id: "E"
```

No site de receitas da família, o diagrama representa:

| Commit | O que aconteceu |
| :---: | :--- |
| **A** | Estrutura e receitas básicas do site |
| **B** | Receita de feijoada adicionada |
| **C** | Quantidade de sal da feijoada corrigida |
| **D e E** | Pudim e brigadeiro adicionados na branch `feature` |

A `main` aponta para `C` e a `feature` aponta para `E`. Quando um novo commit é feito, o Git avança automaticamente o ponteiro da **branch ativa**, enquanto as demais branches permanecem onde estavam.

### Comandos Principais de Branches

| Comando | O que faz |
| :--- | :--- |
| `git branch` | Lista as branches locais (use `-a` para incluir as remotas) |
| `git branch <nome>` | Cria uma branch sem entrar nela |
| `git switch <nome>` | Troca para uma branch existente |
| `git switch -c <nome>` | Cria a branch e já troca para ela |
| `git branch -d <nome>` | Apaga uma branch **já integrada** (seguro) |
| `git branch -D <nome>` | **Força** a remoção de uma branch mesmo com commits ainda não integrados |

> [!TIP]
> Você verá `git checkout` em muitos tutoriais antigos para trocar de branch. Prefira `git switch` no dia a dia: ele foi criado para deixar a troca de branches mais explícita e menos sujeita a erros.

### Remote-Tracking Branches (`origin/main`)

Além das suas branches locais em `.git/refs/heads/`, o Git mantém **remote-tracking branches** (branches de rastreamento remoto) em `.git/refs/remotes/origin/` — como `origin/main`.

Elas funcionam como "marcadores somente leitura" que indicam onde cada branch estava no servidor remoto da última vez que você sincronizou com `git fetch` ou `git pull`. Você não faz commits diretamente em `origin/main`; você trabalha na sua `main` local e depois envia as mudanças com `git push`.

---

## 2. O Papel do Ponteiro `HEAD`

Com várias branches no projeto, o Git precisa saber em qual delas você está trabalhando agora. Essa informação fica no arquivo `.git/HEAD`.

No estado normal, o `HEAD` não aponta direto para um commit — ele aponta para uma **branch**, e a branch aponta para o commit:

```bash
cat .git/HEAD
```

```text
ref: refs/heads/main
```

```text
HEAD  →  main  →  commit C
```

### Como o Git usa essa cadeia

1. Ao rodar `git commit`, o Git lê o `HEAD` e vê que está na `main`.
2. Cria o novo commit tendo `C` como pai (`parent`).
3. Move o ponteiro `main` para o novo commit. O `HEAD` continua apontando para `main`.

Ao trocar de branch com `git switch feature`, o Git apenas atualiza o conteúdo de `.git/HEAD` para `ref: refs/heads/feature` e ajusta os arquivos no *Working Directory*.

### Navegando no Histórico com `HEAD~` e `HEAD^`

Você pode referenciar commits relativos ao `HEAD` sem digitar hashes:

| Expressão | Significado |
| :--- | :--- |
| `HEAD` | Commit atual |
| `HEAD~1` ou `HEAD^` | Primeiro pai do commit atual (equivalentes em histórico linear) |
| `HEAD~3` | Três gerações atrás seguindo sempre o primeiro pai |
| `HEAD^2` | **Segundo pai** de um *merge commit* (a branch que foi mesclada) |

```bash
# Mostra o que mudou dois commits atrás
git show HEAD~2

# Em um merge commit, mostra o último commit da branch que foi mesclada
git show HEAD^2
```

> [!NOTE]
> **Diferença entre `~` (til) e `^` (acento circunflexo):**
> - **`~N`** caminha **N gerações para trás** seguindo sempre o primeiro pai (`HEAD~2` = avô).
> - **`^N`** escolhe qual **pai lateral** seguir em um *merge commit* (`HEAD^1` = branch onde você estava; `HEAD^2` = branch que foi integrada no merge).

---

## 3. O Estado de *Detached HEAD*

### 3.1 O que é?

No estado de **Detached HEAD** (*HEAD solto*), o `HEAD` aponta **diretamente para um commit**, sem passar por nenhuma branch:

```text
Normal:    HEAD  →  main  →  commit C
Detached:  HEAD  →  commit B    (a main continua em commit C)
```

Nesse estado, você está inspecionando um ponto específico do histórico que não pertence a nenhuma linha ativa de desenvolvimento.

### 3.2 Quando ocorre?

Acontece quando você navega diretamente para um hash de commit, uma tag ou uma remote-tracking branch:

```bash
git checkout 3b7e5d1          # abre o projeto exatamente como era nesse commit
git checkout v1.0.0           # abre a versão marcada pela tag v1.0.0
git switch --detach HEAD~2    # vai explicitamente para dois commits atrás
```

O Git exibe um aviso informando que você está em *detached HEAD*. **Isso não é um erro** — é apenas um alerta.

**Exemplo no site de receitas:** alguém comenta que a receita do pudim da primeira edição (`v1.0.0`) era melhor. Você faz checkout da tag `v1.0.0` e lê a receita exatamente como era naquela época.

### 3.3 Qual é o risco?

> [!WARNING]
> Commits criados em *Detached HEAD* não pertencem a nenhuma branch. Se você voltar para a `main` sem criar uma branch para salvá-los, eles ficam "órfãos" e serão removidos pela limpeza automática (*garbage collection*) do Git depois de algum tempo.

### 3.4 Como voltar com segurança

**Caso 1 — Só consultou, sem fazer commits:** basta voltar para a sua branch.

```bash
git switch main
```

**Caso 2 — Fez commits (ex.: corrigiu a medida do pudim) e quer mantê-los:** crie uma branch na posição atual antes de sair.

```bash
git switch -c correcao-pudim
```

**Caso 3 — Já saiu do *Detached HEAD* e os commits parecem ter sumido:** o `git reflog` registra os movimentos recentes do `HEAD`, permitindo resgatar o hash perdido:

```bash
git reflog
```

```text
7d2e4f1 HEAD@{0}: checkout: moving from 5a9c3e8 to main
5a9c3e8 HEAD@{1}: commit: fix: corrige a medida do pudim
3b7e5d1 HEAD@{2}: checkout: moving from main to 3b7e5d1
```

Com o hash `5a9c3e8` em mãos, crie uma branch apontando diretamente para ele:

```bash
git switch -c recuperado 5a9c3e8
```

---

## ✅ Checklist de Revisão

- [ ] Entendo que uma branch no Git é um ponteiro leve de 41 bytes para um commit, e sei diferenciar `git branch -d` de `git branch -D`.
- [ ] Sei o que são **remote-tracking branches** (como `origin/main`) e como elas se relacionam com `git fetch`.
- [ ] Consigo explicar a diferença entre `HEAD~1`, `HEAD~3` e `HEAD^2` (em merge commits).
- [ ] Sei o que é **Detached HEAD** e como salvar ou recuperar commits feitos nesse estado usando `git switch -c` e `git reflog`.

---

## 📚 Referências

- [Pro Git Book (PT-BR) — Branches no Git em Poucas Palavras](https://git-scm.com/book/pt-br/v2/Branches-no-Git-Branches-no-Git-em-Poucas-Palavras)
- [Pro Git Book (PT-BR) — Branches Remotos](https://git-scm.com/book/pt-br/v2/Branches-no-Git-Branches-Remotos)
- [Learn Git Branching (Interativo em PT-BR)](https://learngitbranching.js.org/?locale=pt_BR)

---

[⬅️ Anterior: 05. Anatomia de um Commit e Conventional Commits](./05-anatomia-de-um-commit-e-conventional-commits.md) | [📚 Índice de Conceitos](./README.md) | [Próximo: 07. Estratégias de Integração: Merge vs. Rebase ➡️](./07-estrategias-de-integracao-merge-vs-rebase.md)
