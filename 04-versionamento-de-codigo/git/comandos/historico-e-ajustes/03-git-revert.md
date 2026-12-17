# 03. git revert — Desfazendo Commits de Forma Segura

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Histórico e Ajustes](./README.md)

## 🎯 O que faz

O `git revert` desfaz as alterações introduzidas por um commit específico **criando um novo commit** com as mudanças inversas. Diferente do [`git reset`](./02-git-reset.md), ele não apaga nem reescreve o histórico anterior — por isso é a forma segura e recomendada de desfazer erros em branches compartilhadas com a equipe.

> 💡 **Analogia — A Errata no Caderno:**
> Imagine que você registrou uma anotação incorreta no livro-ata da empresa. Em vez de arrancar a página (o que geraria confusão para quem já leu), você escreve uma **nova anotação corrigindo a anterior**. Todo o histórico fica preservado e auditável.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git revert <commit>` | Cria um novo commit desfazendo exatamente o commit informado. | Para desfazer um commit já publicado em uma branch compartilhada. |
| `git revert HEAD` | Desfaz o commit mais recente da branch atual. | Quando você percebe logo após o push que o último commit quebrou algo. |
| `git revert --no-commit <commit>` (ou `-n`) | Aplica as alterações inversas na *staging area* sem criar o commit automaticamente. | Quando você quer revisar as mudanças ou reverter vários commits em um único commit. |
| `git revert -m 1 <merge-commit>` | Reverte um **commit de merge**, indicando qual pai (`1` = branch principal) deve ser mantido. | Quando precisa desfazer um Pull Request inteiro que já foi mesclado na `main`. |
| `git revert --continue` | Conclui o revert após você resolver conflitos manualmente. | Quando o revert pausou por causa de conflitos. |
| `git revert --abort` | Cancela um revert em andamento e restaura o estado anterior. | Quando o conflito ficou complexo e você prefere desistir da operação. |

---

## 💻 Exemplos Práticos e Saída Esperada

Primeiro, localize o hash do commit que deseja desfazer:

```bash
git log --oneline
```

```console
a1b2c3d Corrige validacao do formulario
e4f5a6b Adiciona tela de cadastro
9c8d7e6 Cria estrutura inicial
```

### 1. Desfazer o último commit (`HEAD`)

```bash
git revert HEAD
```

```console
[main 4f5e6d7] Revert "Corrige validacao do formulario"
 1 file changed, 2 insertions(+), 5 deletions(-)
```

O Git abre o editor com uma mensagem sugerida (`Revert "..."`); ao salvar e fechar, o novo commit é criado.

### 2. Desfazer um commit específico

```bash
git revert e4f5a6b
```

O Git calcula o inverso apenas de `e4f5a6b`, mantendo intactas as alterações dos commits posteriores.

### 3. Preparar a reversão sem commitar imediatamente (`--no-commit`)

```bash
git revert --no-commit HEAD
```

As alterações inversas são aplicadas diretamente na **staging area** (*índice*) e no diretório de trabalho. Por isso, para inspecionar o que será revertido, use **`git diff --staged`**:

```bash
git status --short
git diff --staged
```

```console
M  src/validacao.js
```

Quando estiver tudo certo, basta criar o commit diretamente (não é necessário rodar `git add`, a menos que você edite arquivos adicionais):

```bash
git commit -m "revert: desfaz alteracao na validacao do formulario"
```

### 4. Reverter um commit de merge (`-m 1`)

Commits de merge possuem dois pais: o pai `1` geralmente é a branch que **recebeu** o merge (ex.: `main`), e o pai `2` é a branch que foi **mesclada** (ex.: `feature/pagamento`). O Git precisa saber qual lado preservar:

```bash
git revert -m 1 7a8b9c0
```

```console
[main 2b3c4d5] Revert "Merge pull request #42 from equipe/feature-pagamento"
 4 files changed, 12 insertions(+), 89 deletions(-)
```

### 5. Resolvendo conflitos durante o revert

Se alterações posteriores tocaram nas mesmas linhas, o Git pausa a operação:

```bash
# 1. Veja quais arquivos têm conflito
git status

# 2. Resolva os conflitos manualmente no editor e salve

# 3. Marque os arquivos como resolvidos e continue
git add <arquivo>
git revert --continue
```

Para cancelar tudo e voltar ao estado anterior:

```bash
git revert --abort
```

---

## 🗺️ Diagrama Visual

```mermaid
gitGraph
    commit id: "9c8d7e6 (Inicial)"
    commit id: "e4f5a6b (Cadastro)"
    commit id: "a1b2c3d (Commit incorreto)"
    commit id: "4f5e6d7 (Revert a1b2c3d)"
```

O commit `a1b2c3d` permanece visível no histórico, enquanto o novo commit `4f5e6d7` aplica exatamente as alterações inversas para restaurar o comportamento correto.

---

## ⚖️ `git revert` ou `git reset`?

| Critério | `git revert` | [`git reset`](./02-git-reset.md) |
| :--- | :--- | :--- |
| **O que faz no histórico** | Adiciona um novo commit que anula o anterior. | Move o ponteiro da branch para trás, removendo commits da linha atual. |
| **Reescreve histórico?** | Não | Sim |
| **Uso em branches compartilhadas** | Recomendado e seguro | Evitar (exige force push e quebra a equipe) |
| **Uso em commits apenas locais** | Funciona, mas pode poluir o log | Ideal para limpar antes de abrir PR |

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> Precisa desfazer algo que **já está na `main`** ou em uma branch com outros colegas? Use **`git revert`** sem hesitar. Você poderá enviar o resultado com um `git push` comum, sem precisar de `--force`.

> [!WARNING]
> **Atenção ao reverter um merge (`-m 1`) e tentar mesclar a mesma feature depois:**
> Como o histórico da `main` já contém o commit de merge original, o Git entenderá que aqueles commits já foram integrados. Se quiser reintroduzir a feature no futuro, você precisará reverter o *commit de revert* ou recriar os commits com [`git cherry-pick`](./06-git-cherry-pick.md) / [`git rebase`](./05-git-rebase.md).

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-revert`](https://git-scm.com/docs/git-revert)
- [Pro Git — Desfazendo Coisas](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Desfazendo-Coisas)
- [Comando relacionado: `git reset`](./02-git-reset.md)
- [Guia: Desfazendo erros e salvando seu dia](../../guias/guia-04-desfazendo-erros-e-salvando-seu-dia.md)

---

[⬅️ Anterior: git reset](./02-git-reset.md) | [📚 Índice da Categoria](./README.md) | [Próximo: git stash ➡️](./04-git-stash.md)
