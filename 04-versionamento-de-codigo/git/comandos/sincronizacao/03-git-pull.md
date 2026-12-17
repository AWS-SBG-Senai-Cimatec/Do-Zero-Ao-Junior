# 03. git pull — Baixando e Integrando Código Remoto

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Sincronização](./README.md)

## 🎯 O que faz

O `git pull` é o comando do dia a dia para trazer o trabalho dos seus colegas para a sua branch atual. Ele executa **duas etapas de uma vez**: primeiro baixa as atualizações do servidor remoto (`git fetch`) e, em seguida, tenta integrá-las automaticamente ao seu histórico local (por padrão via `git merge`, ou via `git rebase` quando solicitado).

> 💡 **Analogia — Buscando a Carta e Colando no seu Caderno:**
> Diferente do [`git fetch`](./02-git-fetch.md) (que só olha pela janela), o `git pull` é ir até a agência, **pegar a carta, trazer para dentro de casa e colar o conteúdo dela diretamente nos seus cadernos**. Prático e rápido — desde que sua mesa esteja organizada antes de começar.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git pull` | Baixa e integra alterações da branch remota rastreada pela branch atual. | No fluxo diário, quando o rastreamento (`upstream`) já está configurado. |
| `git pull origin <branch>` | Baixa e integra explicitamente uma branch específica do remoto `origin`. | Para atualizar sua branch atual com outra branch remota (ex.: `git pull origin main`). |
| `git pull --rebase` | Em vez de criar um commit de merge, reaplica seus commits locais no topo do histórico remoto. | Para manter o histórico linear e limpo, sem commits de merge desnecessários. |
| `git pull --ff-only` | Só atualiza se for possível avançar diretamente (*fast-forward*), sem criar commit de merge. | Quando você quer atualizar a `main` com segurança e ser avisado caso haja divergência. |

---

## 💻 Exemplos Práticos e Saída Esperada

### 1. `git pull` padrão (com merge)

Baixa as alterações do remoto e cria um **commit de merge** automático caso existam commits novos nos dois lados:

```bash
git pull
```

```console
remote: Enumerating objects: 4, done.
remote: Counting objects: 100% (4/4), done.
remote: Compressing objects: 100% (2/2), done.
Unpacking objects: 100% (2/2), 650 bytes | 650.00 KiB/s, done.
From https://github.com/usuario/seu-repositorio
   f5a6b7c..8a9b0c1  main       -> origin/main
Merge made by the 'ort' strategy.
 README.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### 2. `git pull --rebase` (linha do tempo limpa)

"Levanta" seus commits locais temporariamente, coloca os commits novos da equipe por baixo e reaplica os seus no topo:

```bash
git pull --rebase
```

```console
From https://github.com/usuario/seu-repositorio
   8a9b0c1..d1e2f3a  main       -> origin/main
Successfully rebased and updated refs/heads/main.
```

### 3. `git pull --ff-only` (atualização sem divergência)

Se a sua branch local e a remota divergiram, o Git **recusa** criar um merge automático e pede que você escolha como integrar:

```bash
git pull --ff-only
```

```console
fatal: Not possible to fast-forward, aborting.
```

### 4. Tratando um conflito durante o `git pull`

Se você e um colega editaram as mesmas linhas de um arquivo, o `git pull` pausa a integração e sinaliza o conflito:

```console
Auto-merging src/app.js
CONFLICT (content): Merge conflict in src/app.js
Automatic merge failed; fix conflicts and then commit the result.
```

Passo a passo para resolver com calma:

```bash
# 1. Veja quais arquivos estão em conflito
git status

# 2. Abra o arquivo, resolva os marcadores (<<<<<<<, =======, >>>>>>>) e salve

# 3. Marque o arquivo como resolvido
git add src/app.js

# 4. Conclua a integração
git commit          # se usou git pull padrão (merge)
# ou:
git rebase --continue  # se usou git pull --rebase
```

Se quiser desistir e voltar ao estado anterior ao `pull`:

```bash
git merge --abort   # para pull padrão
# ou:
git rebase --abort  # para pull --rebase
```

---

## 🗺️ Diagrama Visual

```mermaid
flowchart TD
    START["Executar git pull"] --> FETCH["1. git fetch (baixa commits de origin/main)"]
    FETCH --> CHECK{"Históricos divergiram?"}
    CHECK -- "Não (fast-forward)" --> FF["Avança ponteiro local diretamente"]
    CHECK -- "Sim + modo padrão" --> MERGE["2. git merge (cria commit de merge)"]
    CHECK -- "Sim + --rebase" --> REBASE["2. git rebase (reaplica seus commits no topo)"]
    CHECK -- "Sim + --ff-only" --> ABORT["Aborta sem alterar nada"]
```

---

## 🛡️ Boas Práticas e Cuidados

> [!WARNING]
> **Sempre rode `git status` antes de dar `git pull`.**
> Se você tiver alterações não commitadas nos mesmos arquivos que mudaram no remoto, o Git bloqueará o `pull` para proteger seu trabalho. Faça um commit ou guarde-as temporariamente com [`git stash`](../historico-e-ajustes/04-git-stash.md).

> [!TIP]
> Se você prefere evitar commits de merge acidentais ao rodar `git pull`, pode definir `--ff-only` ou `--rebase` como comportamento padrão no Git:
> ```bash
> git config --global pull.ff only
> # ou
> git config --global pull.rebase true
> ```

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-pull`](https://git-scm.com/docs/git-pull)
- [Guia: Resolvendo conflitos de merge passo a passo](../../guias/guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md)
- [Conceito: Estratégias de integração — Merge vs. Rebase](../../conceitos/07-estrategias-de-integracao-merge-vs-rebase.md)
- [Comando relacionado: `git merge`](../ramificacao/03-git-merge.md)

---

[⬅️ Anterior: git fetch](./02-git-fetch.md) | [📚 Índice da Categoria](./README.md) | [Próximo: git push ➡️](./04-git-push.md)
