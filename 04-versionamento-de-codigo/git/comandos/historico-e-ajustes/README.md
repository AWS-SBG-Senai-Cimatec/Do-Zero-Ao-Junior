# 🕰️ Histórico e Ajustes (Desfazendo Erros e Reorganizando Commits)

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › Histórico e Ajustes

> 💡 **A Analogia Central — A Caixa de Ferramentas do Editor:**
> Desenvolver software não é escrever tudo perfeito de primeira — é revisar, pausar, corrigir e reorganizar. Pense nesta categoria como a **caixa de ferramentas de edição do seu projeto**:
>
> - Precisa descartar um rascunho ainda não salvo? Use [`git restore`](./01-git-restore.md).
> - Precisa pausar um quebra-cabeça na mesa para atender uma urgência? Use [`git stash`](./04-git-stash.md).
> - Quer voltar páginas do seu caderno local? Use [`git reset`](./02-git-reset.md).
> - Quer desfazer algo que já foi compartilhado com a equipe sem apagar o passado? Use [`git revert`](./03-git-revert.md).
> - Quer reorganizar a ordem dos capítulos ou atualizar a base do seu trabalho? Use [`git rebase`](./05-git-rebase.md).
> - Quer trazer apenas uma página específica de outro caderno? Use [`git cherry-pick`](./06-git-cherry-pick.md).

---

## 🧭 Qual Comando Usar para Desfazer ou Ajustar?

```mermaid
flowchart TD
    START["O que você precisa fazer?"] --> Q1{"A alteração já foi commitada?"}

    Q1 -- "Não" --> Q2{"Quer guardar para depois ou descartar?"}
    Q2 -- "Guardar temporariamente" --> STASH["git stash"]
    Q2 -- "Descartar ou tirar do staging" --> RESTORE["git restore"]

    Q1 -- "Sim" --> Q3{"Quer desfazer ou reorganizar commits?"}
    Q3 -- "Desfazer commit" --> Q4{"Já foi enviado para branch compartilhada?"}
    Q4 -- "Sim (ex: main)" --> REVERT["git revert (cria novo commit inverso)"]
    Q4 -- "Não (apenas local)" --> RESET["git reset (--soft / --mixed / --hard)"]

    Q3 -- "Reorganizar / copiar" --> Q5{"Uma sequência inteira ou commits pontuais?"}
    Q5 -- "Reaplicar sequência sobre nova base" --> REBASE["git rebase"]
    Q5 -- "Trazer 1 ou mais commits específicos" --> CHERRY["git cherry-pick"]
```

---

## 📚 Resumo dos Comandos desta Categoria

| # | Comando | O que faz | Reescreve histórico? | Seguro em branch compartilhada? |
| :--- | :--- | :--- | :--- | :--- |
| **01** | [`git restore`](./01-git-restore.md) | Restaura arquivos no diretório de trabalho ou remove arquivos da *staging area*. | Não | Sim (atua apenas localmente) |
| **02** | [`git reset`](./02-git-reset.md) | Move o ponteiro da branch para um commit anterior (`--soft`, `--mixed`, `--hard`). | Sim | Não (use apenas em commits locais) |
| **03** | [`git revert`](./03-git-revert.md) | Cria um **novo commit** que desfaz as alterações de um commit anterior. | Não | Sim (recomendado para equipes) |
| **04** | [`git stash`](./04-git-stash.md) | Guarda temporariamente alterações não commitadas para limpar o diretório de trabalho. | Não | Sim (pilha estritamente local) |
| **05** | [`git rebase`](./05-git-rebase.md) | Reaplica commits sobre uma nova base ou edita commits interativamente (`-i`). | Sim | Não (apenas em branches pessoais) |
| **06** | [`git cherry-pick`](./06-git-cherry-pick.md) | Aplica as alterações de um ou mais commits específicos na branch atual. | Não | Sim (cria novos commits no topo) |

---

> [!IMPORTANT]
> **Regra de Ouro:** comandos que **reescrevem o histórico** (`git reset` e `git rebase`) alteram os hashes dos commits. Use-os livremente na sua branch local antes de compartilhar, mas **evite usá-los em branches públicas** onde outras pessoas já basearam o trabalho delas.

---

[⬅️ Anterior: git push](../sincronizacao/04-git-push.md) | [📚 Comandos de Git](../README.md) | [Próximo: 01. git restore ➡️](./01-git-restore.md)
