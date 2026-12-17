# 05. git rebase — Reaplicando Commits sobre uma Nova Base

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Histórico e Ajustes](./README.md)

## 🎯 O que faz

O `git rebase` reaplica os commits da sua branch atual sobre uma nova base (como a versão mais recente da `main`), criando um histórico **linear e limpo**, sem commits de merge extras. No modo interativo (`-i`), ele também permite **editar mensagens, unir, reordenar ou remover** commits locais antes de abrir um Pull Request.

> 💡 **Analogia — Atualizando a Base do Relatório:**
> Imagine que você copiou um relatório da empresa para escrever a sua seção, mas enquanto trabalhava, a equipe atualizou os capítulos iniciais. Em vez de entregar um documento remendado, você pega a versão mais recente do relatório oficial e **encaixa as suas páginas limpinhas no final dela**.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git rebase <branch>` | Reaplica os commits da branch atual sobre o topo de `<branch>`. | Para atualizar sua feature branch com as novidades mais recentes da `main`. |
| `git rebase -i HEAD~<n>` | Abre o **rebase interativo** para os últimos `n` commits locais. | Para limpar commits (`squash`, `fixup`, `reword`, `drop`) antes de abrir um PR. |
| `git rebase --continue` | Continua o rebase após você resolver conflitos e rodar `git add`. | Durante a resolução de conflitos em um rebase pausado. |
| `git rebase --skip` | Ignora o commit atual em conflito e passa para o próximo commit da fila. | Quando as mudanças daquele commit já existem na nova base e ele ficou redundante. |
| `git rebase --abort` | Cancela toda a operação e devolve a branch exatamente ao estado original. | Quando o rebase gerou muitos conflitos e você prefere desistir com segurança. |

---

## 💻 Exemplos Práticos e Saída Esperada

### 1. Rebase simples: atualizando sua feature branch com a `main`

Primeiro, garanta que suas referências remotas estão atualizadas (`git fetch`), entre na sua branch e execute o rebase:

```bash
git fetch origin
git switch minha-feature
git rebase origin/main
```

```console
Successfully rebased and updated refs/heads/minha-feature.
```

Os commits exclusivos da `minha-feature` são reaplicados um por um no topo de `origin/main`, recebendo **novos hashes** (pois agora têm um novo commit pai).

### 2. Rebase interativo (`git rebase -i HEAD~n`)

Ideal para organizar commits bagunçados (como `"fix typo"`, `"wip"`) antes de pedir code review:

```bash
git rebase -i HEAD~3
```

O Git abre o seu editor de texto com a lista dos últimos 3 commits (do mais antigo para o mais recente):

```console
pick a1b2c3d feat(login): cria formulario de autenticacao
pick e4f5a6b fix: corrige erro de digitacao no botao
pick 9c8d7e6 wip: teste temporario
```

Basta trocar a palavra `pick` na frente de cada linha pela ação desejada, salvar e fechar:

| Ação | Abreviação | O que faz |
| :--- | :--- | :--- |
| `pick` | `p` | Mantém o commit exatamente como está. |
| `reword` | `r` | Mantém as alterações, mas abre o editor para **renomear a mensagem** do commit. |
| `squash` | `s` | **Une** este commit ao commit anterior e permite combinar as mensagens. |
| `fixup` | `f` | **Une** este commit ao anterior, **descartando** a mensagem dele (ótimo para ajustes pequenos). |
| `drop` | `d` | **Remove** completamente o commit do histórico. |

Exemplo editado:

```console
reword a1b2c3d feat(login): cria formulario de autenticacao
fixup  e4f5a6b fix: corrige erro de digitacao no botao
drop   9c8d7e6 wip: teste temporario
```

Ao salvar, os 3 commits se transformam em 1 único commit limpo e bem descrito.

### 3. Resolvendo conflitos durante o rebase (`--continue`, `--skip`, `--abort`)

Se o Git encontrar alterações incompatíveis ao reaplicar um commit, ele pausa o processo:

```bash
# 1. Veja os arquivos em conflito
git status

# 2. Abra os arquivos, resolva os conflitos e salve

# 3. Marque os arquivos como resolvidos
git add <arquivo>

# 4. Continue reaplicando os próximos commits
git rebase --continue
```

Se perceber que o commit atual não precisa mais ser aplicado (por exemplo, a correção já foi feita na `main`):

```bash
git rebase --skip
```

E se quiser cancelar tudo e voltar ao ponto de partida:

```bash
git rebase --abort
```

### 4. Relação com `git push --force-with-lease`

Se você já havia enviado `minha-feature` para o GitHub antes de fazer o rebase, os hashes mudaram e um `git push` comum será rejeitado. Para atualizar a **sua branch pessoal** com segurança, use:

```bash
git push --force-with-lease origin minha-feature
```

---

## 🗺️ Diagrama Visual

```mermaid
flowchart LR
    subgraph ANTES["Antes do git rebase main"]
        direction LR
        A1["A"] --> B1["B"] --> C1["C (main)"]
        B1 --> D1["D"] --> E1["E (minha-feature)"]
    end

    subgraph DEPOIS["Depois do git rebase main"]
        direction LR
        A2["A"] --> B2["B"] --> C2["C (main)"] --> D2["D'"] --> E2["E' (minha-feature)"]
    end

    ANTES --> DEPOIS
```

Note que `D'` e `E'` contêm as mesmas alterações de `D` e `E`, mas são **novos commits** com hashes diferentes.

---

## ⚖️ `git rebase` ou `git merge`?

| Critério | `git rebase` | [`git merge`](../ramificacao/03-git-merge.md) |
| :--- | :--- | :--- |
| **Formato do histórico** | Linear e reto, sem commits de merge extras. | Preserva a bifurcação real com commit de merge. |
| **Reescreve hashes?** | Sim (cria novos commits). | Não (preserva todos os hashes originais). |
| **Quando preferir** | Para atualizar sua branch pessoal ou limpar commits locais antes do PR. | Para integrar branches compartilhadas ou preservar o contexto exato de quando ocorreu o merge. |

---

## 🛡️ Boas Práticas e Cuidados

> [!CAUTION]
> **Regra de Ouro do Rebase:** nunca faça rebase de commits que já estão em uma **branch pública/compartilhada** (como `main` ou `develop`). Como o rebase gera novos hashes, todos os colegas baseados naquela branch sofrerão conflitos duplicados e histórico quebrado.

> [!TIP]
> Sempre confira `git status` antes de iniciar um rebase. Se houver alterações não commitadas, faça um commit temporário ou guarde com [`git stash`](./04-git-stash.md).

> [!NOTE]
> Se um rebase interativo der errado mesmo depois de concluído, lembre-se de que você sempre pode resgatar o estado anterior usando `git reflog` (veja em [`git reset`](./02-git-reset.md)).

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-rebase`](https://git-scm.com/docs/git-rebase)
- [Pro Git — Branches no Git: Rebase](https://git-scm.com/book/pt-br/v2/Branches-no-Git-Rebase)
- [Conceito: Estratégias de integração — Merge vs. Rebase](../../conceitos/07-estrategias-de-integracao-merge-vs-rebase.md)
- [Guia: Mantendo o histórico limpo com Rebase](../../guias/guia-05-mantendo-o-historico-limpo-com-rebase.md)
- [Comando relacionado: `git push --force-with-lease`](../sincronizacao/04-git-push.md)

---

[⬅️ Anterior: git stash](./04-git-stash.md) | [📚 Índice da Categoria](./README.md) | [Próximo: git cherry-pick ➡️](./06-git-cherry-pick.md)
