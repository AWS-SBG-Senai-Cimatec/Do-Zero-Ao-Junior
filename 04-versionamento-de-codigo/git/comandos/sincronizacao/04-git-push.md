# 04. git push — Publicando Commits no Repositório Remoto

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Sincronização](./README.md)

## 🎯 O que faz

O `git push` envia os commits da sua branch local para o repositório remoto (como o GitHub), tornando o seu trabalho visível e acessível para toda a equipe. Até você rodar `git push`, todos os seus commits existem apenas no seu computador.

> 💡 **Analogia — Enviando a Sua Carta para o Mundo:**
> Agora é o caminho inverso. Você escreveu cartas incríveis na sua mesa (criou commits locais) e quer compartilhá-las com a equipe. O `git push` é o momento em que você coloca essas cartas no malote e **despacha para a agência central na nuvem**.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git push -u origin <branch>` | Envia a branch e cria o vínculo de rastreamento (*upstream*) com o remoto. | Na **primeira vez** que você publica uma branch local nova. |
| `git push` | Envia os novos commits da branch atual para o remoto já vinculado. | No dia a dia, depois que o `-u` já foi configurado. |
| `git push --tags` | Envia todas as tags locais (como versões `v1.0.0`) para o remoto. | Ao publicar uma release ou marco de versão, pois o `git push` comum não envia tags. |
| `git push origin --delete <branch>` | Remove uma branch diretamente no repositório remoto. | Para fazer faxina no GitHub após um Pull Request ser mesclado. |
| `git push --force-with-lease` | Sobrescreve o histórico remoto **somente se** ninguém tiver enviado novos commits desde o seu último `fetch`. | Após reescrever histórico (com `rebase` ou `commit --amend`) em uma **branch pessoal**. |

---

## 💻 Exemplos Práticos e Saída Esperada

### 1. Publicar uma branch nova pela primeira vez (`-u`)

O parâmetro `-u` (`--set-upstream`) cria a amarração permanente entre sua branch local e a remota:

```bash
git push -u origin minha-feature
```

```console
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 340 bytes | 340.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
remote:
remote: Create a pull request for 'minha-feature' on GitHub by visiting:
remote:      https://github.com/usuario/seu-repositorio/pull/new/minha-feature
remote:
To https://github.com/usuario/seu-repositorio.git
 * [new branch]      minha-feature -> minha-feature
branch 'minha-feature' set up to track 'origin/minha-feature'.
```

### 2. Enviar novos commits depois do `-u` configurado

Nas próximas vezes em que você commitar na mesma branch, basta digitar:

```bash
git push
```

```console
To https://github.com/usuario/seu-repositorio.git
   1a2b3c4..5d6e7f8  minha-feature -> minha-feature
```

### 3. Publicar tags de versão (`--tags`)

```bash
git tag v1.0.0
git push --tags
```

```console
To https://github.com/usuario/seu-repositorio.git
 * [new tag]         v1.0.0 -> v1.0.0
```

### 4. Apagar uma branch no repositório remoto (`--delete`)

```bash
git push origin --delete branch-antiga
```

```console
To https://github.com/usuario/seu-repositorio.git
 - [deleted]         branch-antiga
```

### 5. Force push seguro em branch pessoal (`--force-with-lease`)

Quando você reorganiza seus commits locais com [`git rebase`](../historico-e-ajustes/05-git-rebase.md) ou `git commit --amend`, o histórico diverge e o Git recusa o `push` comum. O `--force-with-lease` permite atualizar sua branch sem risco de sobrescrever trabalho invisível de colegas:

```bash
git push --force-with-lease origin minha-branch
```

```console
To https://github.com/usuario/seu-repositorio.git
 + a1b2c3d...e4f5a6b minha-branch -> minha-branch (forced update)
```

---

## 🗺️ Diagrama Visual

```mermaid
sequenceDiagram
    participant Local as "Repositório Local (minha-feature)"
    participant Remote as "Repositório Remoto (origin)"

    Local->>Remote: git push -u origin minha-feature
    Remote-->>Local: Branch criada e vinculada (tracking)
    Note over Local: Novo commit local (5d6e7f8)
    Local->>Remote: git push
    Remote-->>Local: Atualizado (1a2b3c4..5d6e7f8)
```

---

## 🛡️ Boas Práticas e Cuidados

> [!CAUTION]
> **NUNCA use `git push --force` (nem `--force-with-lease`) em branches compartilhadas como `main`, `master` ou `develop`!**
> Reescrever o histórico de uma branch onde outras pessoas trabalham quebra o repositório de toda a equipe e pode causar perda definitiva de commits. Em branches compartilhadas, use sempre [`git revert`](../historico-e-ajustes/03-git-revert.md) para desfazer erros.

> [!TIP]
> Se o `git push` for rejeitado com a mensagem `Updates were rejected because the remote contains work that you do not have locally`, significa que alguém publicou commits novos antes de você. Execute [`git pull`](./03-git-pull.md) (ou `git pull --rebase`), resolva eventuais conflitos e tente o `git push` novamente.

> [!NOTE]
> `git push origin --delete <branch>` apaga apenas a branch no servidor remoto. Para apagar também a cópia local, use `git branch -d <branch>`.

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-push`](https://git-scm.com/docs/git-push)
- [Guia: Fluxo de trabalho com Feature Branches](../../guias/guia-02-fluxo-de-trabalho-com-feature-branches.md)
- [Comando relacionado: `git rebase`](../historico-e-ajustes/05-git-rebase.md)
- [Comando relacionado: `git branch`](../ramificacao/01-git-branch.md)

---

[⬅️ Anterior: git pull](./03-git-pull.md) | [📚 Índice da Categoria](./README.md) | [Próximo: Histórico e Ajustes ➡️](../historico-e-ajustes/README.md)
