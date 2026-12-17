# Guia 05: Mantendo o Histórico Limpo com Git Rebase

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Guias Práticos](./README.md)

Imagine que você está escrevendo um capítulo de um livro em parceria com outra pessoa:
- **Merge tradicional:** você pega as páginas novas do seu parceiro e cola no meio do seu rascunho com uma nota adesiva dizendo *"Ajuste feito em 10/10"*. O livro fica legível, mas cheio de marcas de costura (os *merge commits*).
- **Rebase:** você destaca temporariamente o seu capítulo, atualiza as páginas base com o trabalho mais recente do seu parceiro e depois reescreve o seu capítulo no topo dessa nova base. O resultado é um texto contínuo e perfeitamente linear.

Neste guia você vai praticar o **`git rebase`** e o **`git rebase -i` (interativo)** para atualizar sua branch, consolidar commits de rascunho (*WIP*), lidar com conflitos durante o rebase e integrar tudo na `main` com histórico limpo.

---

## 🎬 Cenário, Objetivos e Pré-requisitos

**Cenário:** Você desenvolveu o módulo de autenticação na branch `feature/autenticacao` em três commits intermediários (`wip: login`, `wip: ajustes`, `feat: auth completa`). Enquanto isso, a `main` avançou com um commit de configuração (`chore: add config`). Seu objetivo é atualizar sua branch sobre a nova `main`, condensar seus 3 commits em 1 único commit semântico e integrar na `main` de forma linear (Fast-Forward).

**Ao final deste guia, você será capaz de:**
- Reaplicar sua feature branch sobre a `main` atualizada com `git rebase main`.
- Compactar commits de rascunho em um único commit limpo usando `git rebase -i` (`squash` / `fixup`).
- Resolver ou cancelar conflitos durante um rebase (`--continue` e `--abort`).
- Integrar a branch limpa na `main` via Fast-Forward e atualizar uma branch remota pessoal com `git push --force-with-lease`.

**Pré-requisitos:**
- Ter concluído os [Guias 02](./guia-02-fluxo-de-trabalho-com-feature-branches.md) e [03](./guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md).
- Leituras recomendadas de apoio:
  - [Estratégias de Integração: Merge vs Rebase](../conceitos/07-estrategias-de-integracao-merge-vs-rebase.md)
  - [Comando `git rebase`](../comandos/historico-e-ajustes/05-git-rebase.md)

---

## 🗺️ Visão Geral do Fluxo

**Antes do rebase** (histórico bifurcado com 3 commits WIP):

```mermaid
gitGraph
    commit id: "1a812f4 docs: init"
    branch feature/autenticacao
    checkout feature/autenticacao
    commit id: "9f04e1d wip: login"
    commit id: "2e15d8f wip: ajustes"
    commit id: "7b31c9a feat: auth"
    checkout main
    commit id: "4a82f1b chore: config"
```

**Depois do `git rebase main` + `git rebase -i` + Fast-Forward na `main`** (histórico linear e limpo):

```mermaid
gitGraph
    commit id: "1a812f4 docs: init"
    commit id: "4a82f1b chore: config"
    commit id: "e91f2a4 feat: modulo auth"
```

---

## 🚀 Passo a Passo Prático

### 1. Preparando o ambiente de laboratório

> [!NOTE]
> O bloco em comando único abaixo usa operadores `&&` e continuação de linha `\` do **Git Bash (Windows)**, **Linux** e **macOS**. Se estiver no **Windows PowerShell 5.1**, abra o **Git Bash** ou execute cada linha separadamente usando `Set-Content -Encoding UTF8` no lugar de `echo >`.

Abra o terminal e execute:

```bash
mkdir lab-git-rebase && cd lab-git-rebase && git init -b main && \
echo "# Lab Rebase" > README.md && git add . && git commit -m "docs: commit inicial" && \
git switch -c feature/autenticacao && \
echo "function login(){}" > auth.js && git add . && git commit -m "wip: login" && \
echo "// fix" >> auth.js && git add . && git commit -m "wip: ajustes" && \
echo "function logout(){}" >> auth.js && git add . && git commit -m "feat: auth completa" && \
git switch main && \
echo "const CONFIG = {};" > config.js && git add . && git commit -m "chore: add config" && \
git switch feature/autenticacao
```

**O que esse script acabou de montar:**
- Criou a branch `main` com o commit inicial (`docs: commit inicial`).
- Criou `feature/autenticacao` com 3 commits de rascunho (`wip: login`, `wip: ajustes`, `feat: auth completa`).
- Simulou um avanço paralelo na `main` (`chore: add config`).
- Posicionou você de volta em `feature/autenticacao`.

---

### 2. Inspecionando a divergência no histórico

Visualize o grafo das branches antes de qualquer operação:

```bash
git log --oneline --graph --all
```

Saída esperada:

```console
* 4a82f1b (main) chore: add config
| * 7b31c9a (HEAD -> feature/autenticacao) feat: auth completa
| * 2e15d8f wip: ajustes
| * 9f04e1d wip: login
|/
* 1a812f4 docs: commit inicial
```

Perceba a bifurcação: `main` e `feature/autenticacao` divergiram a partir de `1a812f4`.

---

### 3. Atualizando a branch com `git rebase main`

Ainda em `feature/autenticacao`, mova a base dos seus commits para o topo da `main`:

```bash
git rebase main
```

Saída esperada:

```console
Successfully rebased and updated refs/heads/feature/autenticacao.
```

**O que aconteceu nos bastidores:**
1. O Git guardou temporariamente seus 3 commits de `feature/autenticacao`.
2. Avançou a base da branch para incluir `4a82f1b` (`chore: add config`) da `main`.
3. Reaplicou seus 3 commits um a um sobre essa nova base (gerando novos hashes).

Confirme a estrutura linear:

```bash
git log --oneline --graph --all
```

Saída esperada:

```console
* 8c52d3a (HEAD -> feature/autenticacao) feat: auth completa
* 5b41e2f wip: ajustes
* 3a04c1d wip: login
* 4a82f1b (main) chore: add config
* 1a812f4 docs: commit inicial
```

---

### 4. Limpando commits com Rebase Interativo (`git rebase -i`)

Os commits `wip: login` e `wip: ajustes` são apenas rascunhos intermediários. Vamos condensar os últimos 3 commits em um único commit semântico:

```bash
git rebase -i HEAD~3
```

O Git abrirá seu editor padrão com uma lista semelhante a esta:

```text
pick 3a04c1d wip: login
pick 5b41e2f wip: ajustes
pick 8c52d3a feat: auth completa

# Commands:
# p, pick <commit> = use commit
# s, squash <commit> = use commit, but meld into previous commit
# f, fixup <commit> = like "squash", but discard this commit's log message
```

Altere `pick` para `squash` (ou `s`) no segundo e no terceiro commit:

```text
pick 3a04c1d wip: login
squash 5b41e2f wip: ajustes
squash 8c52d3a feat: auth completa
```

Salve e feche o editor. Uma segunda tela abrirá para você definir a mensagem final unificada. Apague (ou comente) as mensagens antigas e escreva uma mensagem clara:

```text
feat: implementa modulo completo de autenticacao
```

Salve e feche o editor novamente.

Confira o resultado:

```bash
git log --oneline --graph --all
```

Saída esperada:

```console
* e91f2a4 (HEAD -> feature/autenticacao) feat: implementa modulo completo de autenticacao
* 4a82f1b (main) chore: add config
* 1a812f4 docs: commit inicial
```

---

### 5. Integrando na `main` via Fast-Forward

Agora que `feature/autenticacao` está linearmente à frente da `main`, feche o ciclo integrando a funcionalidade e removendo a branch temporária:

```bash
git switch main
git merge feature/autenticacao
git branch -d feature/autenticacao
git log --oneline --graph
```

Como não há divergência, o Git executa um **Fast-Forward** limpo, sem criar *merge commit* extra!

---

### 6. E se der conflito durante o rebase? (e push após rebase)

Se um commit da sua branch alterou a mesma linha que um commit da `main`, o rebase pausa no commit conflitante e pede sua intervenção:

1. Abra os arquivos marcados como conflito (`git status`), remova os marcadores `<<<<<<<`, `=======`, `>>>>>>>` e salve.
2. Marque como resolvido com `git add <arquivo>`.
3. Continue o rebase (sem rodar `git commit`):
   ```bash
   git rebase --continue
   ```
4. Se quiser desistir e voltar tudo ao estado original antes do rebase:
   ```bash
   git rebase --abort
   ```

> [!IMPORTANT]
> **Já tinha feito `git push` da sua branch pessoal antes do rebase?**  
> Como o rebase gera novos hashes, um `git push` comum será rejeitado pelo remoto. Para atualizar **a sua própria feature branch** com segurança, use:
> ```bash
> git push --force-with-lease
> ```
> Diferente do `--force` cego, o `--force-with-lease` aborta o envio caso outra pessoa tenha enviado commits novos para aquela branch enquanto você fazia o rebase.

> [!CAUTION]
> **Regra de Ouro do Rebase:** nunca faça rebase em branches públicas ou compartilhadas (como `main` ou `develop`). Reescreva apenas branches locais ou exclusivas suas antes de integrar o Pull Request.

---

## 📑 Referência Rápida do Rebase Interativo

| Comando | Sigla | Função |
| :--- | :---: | :--- |
| `pick` | `p` | Mantém o commit exatamente como está. |
| `squash` | `s` | Funde o commit com o anterior e permite editar a mensagem combinada. |
| `fixup` | `f` | Funde o commit com o anterior, descartando a mensagem deste commit. |
| `reword` | `r` | Mantém o commit, mas abre o editor para alterar a mensagem. |
| `drop` | `d` | Remove o commit completamente do histórico. |

---

## 🔧 Resolução de Problemas Comuns

| Sintoma | Causa provável | Como resolver |
| :--- | :--- | :--- |
| `fatal: invalid upstream 'HEAD~3'` | Há menos de 3 commits acessíveis na branch | Verifique a quantidade de commits com `git log --oneline` ou use `git rebase -i --root`. |
| Editor padrão abriu o Vim e não sei salvar | Git está configurado com `vi`/`vim` como editor | Para salvar e sair: `Esc`, digite `:wq`, `Enter`. Para configurar o VS Code como editor: `git config --global core.editor "code --wait"`. |
| Me perdi no meio de vários conflitos no rebase | Múltiplos commits mexeram nas mesmas linhas | Rode `git rebase --abort` para voltar ao estado seguro anterior. |

---

## 🧠 Desafio de Fixação

**Cenário:** Você fez rebase da sua branch pessoal `feature/autenticacao`, que já havia sido enviada anteriormente para o GitHub (apenas você trabalha nela). Ao rodar `git push`, o Git rejeita o envio porque os hashes mudaram. Qual comando é o mais seguro para atualizar sua branch remota?

- [ ] **Opção A:** `git push --force`
- [ ] **Opção B:** `git push --force-with-lease`
- [ ] **Opção C:** `git merge --abort`

<details>
<summary>Ver resposta</summary>

**Resposta correta: Opção B!**

`git push --force-with-lease` atualiza a branch remota após o rebase, mas verifica antes se ninguém enviou commits novos no remoto nesse intervalo — evitando sobrescrever trabalho alheio por acidente.

</details>

---

## ✅ Checklist de Conclusão

- [ ] Criei o laboratório e inspecionei a divergência com `git log --oneline --graph --all`
- [ ] Atualizei a feature branch sobre a `main` com `git rebase main`
- [ ] Consolidei os commits de rascunho em um único commit com `git rebase -i HEAD~3`
- [ ] Integrei o resultado na `main` via Fast-Forward e removi a branch finalizada
- [ ] Entendi como usar `--continue`, `--abort` e `git push --force-with-lease`
- [ ] Memorizei a Regra de Ouro: nunca fazer rebase em branches compartilhadas

---

## 🔗 Referências

- [Documentação oficial do Git — `git-rebase`](https://git-scm.com/docs/git-rebase)
- [Pro Git — Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)
- [Documentação oficial do Git — `git-push` (`--force-with-lease`)](https://git-scm.com/docs/git-push#Documentation/git-push.txt---force-with-leaseltrefnamegt)

---

[⬅️ Anterior: Guia 04 — Desfazendo Erros](./guia-04-desfazendo-erros-e-salvando-seu-dia.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 06 — Pausando com Stash ➡️](./guia-06-pausando-e-resgatando-trabalho-com-stash.md)
