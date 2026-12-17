# 03. git status — Inspeção do Estado do Repositório

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Fluxo Básico](./README.md)

## 🎯 O que faz

O `git status` é a ferramenta de diagnóstico do Git. Ele exibe o estado atual da sua [branch](../ramificacao/README.md) e dos arquivos no diretório de trabalho (*working directory*) e na área de preparação (*staging area*), indicando quais arquivos foram modificados, adicionados, excluídos ou ainda não estão rastreados (*untracked*).

> [!NOTE]
> **Na analogia do fotógrafo:** rodar `git status` é como olhar no visor da câmera e na mesa de seleção antes de registrar o álbum — você confere exatamente o que já foi selecionado e o que ainda está solto.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git status [flags]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git status` | Exibe o relatório completo com dicas de próximos comandos. | Sempre que quiser uma visão detalhada do repositório. |
| `-s` / `--short` | Exibe a saída de forma compacta usando códigos de duas colunas. | Para checar rapidamente múltiplos arquivos alterados. |
| `-b` / `--branch` | Inclui a branch atual e o estado de sincronização com o remoto na saída curta. | Combinado com `-s` (`git status -sb`) no dia a dia. |
| `-uno` / `--untracked-files=no` | Oculta arquivos não rastreados (*untracked*) da listagem. | Para limpar a saída quando há muitos arquivos temporários ou não rastreados na pasta. |

### Entendendo os Códigos de 2 Colunas (`git status -s`)

Na saída resumida (`-s`), cada arquivo recebe um par de letras `XY`:
- **Coluna 1 (`X`)**: estado na **Staging Area** (pronto para commit).
- **Coluna 2 (`Y`)**: estado no **Working Directory** (ainda não preparado com `git add`).

| Código | Significado | Exemplo de Situação |
| :--- | :--- | :--- |
| `M ` *(espaço à direita)* | Modificado e **na Staging Area** | Você editou o arquivo e já rodou `git add`. |
| ` M` *(espaço à esquerda)* | Modificado **apenas no Working Directory** | Você editou um arquivo rastreado, mas ainda não rodou `git add`. |
| `MM` | Modificado na Staging Area **e** modificado novamente depois | Você rodou `git add` e depois editou o arquivo mais uma vez. |
| `A ` | Novo arquivo **adicionado à Staging Area** | Arquivo novo preparado para o próximo commit. |
| `D ` / ` D` | Arquivo **excluído** (na Staging Area / no Working Directory) | Remoção preparada ou ainda não preparada. |
| `??` | Arquivo **não rastreado** (*untracked*) | Arquivo novo que o Git ainda não acompanha. |

---

## 💻 Exemplos Práticos e Saída Esperada

```bash
# Exibe o status completo com instruções detalhadas do Git
git status

# Exibe o status resumido com indicação da branch atual
git status -sb

# Oculta arquivos não rastreados (untracked)
git status -uno
```

**Saída esperada (`git status`):**

```console
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        modified:   index.html

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   style.css

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        script.js
```

**Saída esperada (`git status -sb` para o mesmo cenário):**

```console
## main...origin/main
M  index.html
 M style.css
?? script.js
```

O Git indica que `index.html` está pronto para o commit (*staging area*), `style.css` foi editado mas ainda não foi adicionado e `script.js` é novo e ainda não está rastreado (*untracked*).

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Crie o hábito de consultar o status:** execute `git status` antes de rodar [`git add`](./04-git-add.md), [`git commit`](./05-git-commit.md), [`git switch`](../ramificacao/02-git-switch-e-checkout.md) ou [`git merge`](../ramificacao/03-git-merge.md). Ele não altera nada no projeto — é 100% seguro de rodar a qualquer momento.

> [!WARNING]
> **Evite commits cegos:** nunca faça commit sem conferir o `git status` antes, para não enviar acidentalmente arquivos temporários, configurações locais ou credenciais.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-status` (git-scm.com)](https://git-scm.com/docs/git-status)
- [Zonas e Ciclo de Vida de Arquivos](../../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)
- [O Arquivo `.gitignore`](../../conceitos/08-o-arquivo-gitignore.md)

---

[⬅️ Anterior: 02. git clone](./02-git-clone.md) | [📚 Índice da Categoria](./README.md) | [Próximo: 04. git add ➡️](./04-git-add.md)
