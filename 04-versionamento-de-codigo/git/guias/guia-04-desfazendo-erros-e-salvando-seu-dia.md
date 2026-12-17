# Guia 04: Desfazendo Erros e Salvando Seu Dia

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Guias Práticos](./README.md)

Errar usando Git acontece com todo mundo — de quem escreveu o primeiro commit hoje a quem desenvolve há 15 anos. A diferença é saber **qual ferramenta usar em cada situação** sem entrar em pânico e sem destruir trabalho que não deveria sumir.

Este guia é o seu **manual prático de sobrevivência** com os 6 cenários mais comuns de "socorro, fiz algo errado no Git!" e como resolver cada um com segurança.

---

## 🎬 Cenário, Objetivos e Pré-requisitos

**Cenário:** Durante o desenvolvimento de uma feature, acontecem imprevistos reais: você esquece um arquivo fora do último commit, erra uma mensagem, modifica um arquivo errado, coloca algo sensível na Staging Area, volta commits locais, precisa desfazer algo já publicado no remoto ou até apaga um commit por acidente com `reset --hard`.

**Ao final deste guia, você será capaz de:**
- Escolher entre `--amend`, `restore`, `reset`, `revert` e `reflog` conforme o estado da alteração.
- Corrigir o último commit local sem poluir o histórico.
- Descartar alterações no Working Directory ou removê-las da Staging Area com `git restore`.
- Entender exatamente a diferença entre `git reset --soft`, `--mixed` e `--hard`.
- Desfazer commits já enviados a branches compartilhadas com `git revert`.
- Resgatar commits "perdidos" usando `git reflog`.

**Pré-requisitos:**
- Ter concluído os [Guias 01](./guia-01-iniciando-seu-primeiro-repositorio.md) e [02](./guia-02-fluxo-de-trabalho-com-feature-branches.md).
- Leituras recomendadas de apoio:
  - [Zonas e Ciclo de Vida de Arquivos](../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)
  - [Comando `git restore`](../comandos/historico-e-ajustes/01-git-restore.md)
  - [Comando `git reset`](../comandos/historico-e-ajustes/02-git-reset.md)
  - [Comando `git revert`](../comandos/historico-e-ajustes/03-git-revert.md)

---

## 🗺️ Visão Geral: Qual Comando Usar?

```mermaid
flowchart TD
    Q0{"A alteração já foi commitada?"}
    Q0 -->|"Não"| Q1{"Já passou por git add?"}
    Q1 -->|"Não (Working Directory)"| C2["Caso 2: git restore arquivo"]
    Q1 -->|"Sim (Staging Area)"| C3["Caso 3: git restore --staged arquivo"]

    Q0 -->|"Sim"| Q2{"Já foi enviada com git push?"}
    Q2 -->|"Sim (branch compartilhada)"| C5["Caso 5: git revert hash"]
    Q2 -->|"Não (apenas local)"| Q3{"O que você precisa?"}
    Q3 -->|"Ajustar último commit"| C1["Caso 1: git commit --amend"]
    Q3 -->|"Voltar commits locais"| C4["Caso 4: git reset (--soft / --mixed / --hard)"]
    Q3 -->|"Resgatar commit perdido"| C6["Caso 6: git reflog + git reset"]
```

---

## 🚀 Passo a Passo Prático

> [!NOTE]
> Todos os comandos abaixo funcionam nativamente no **Git Bash (Windows)**, **Linux** e **macOS**. No Windows PowerShell 5.1, substitua `echo "..." > arquivo` por `Set-Content -Path arquivo -Value "..." -Encoding UTF8` e execute um comando por linha em vez de usar `&&`.

### Preparando o laboratório

Crie um repositório isolado para testar os 6 casos sem risco:

```bash
mkdir lab-git-salvando-dia
cd lab-git-salvando-dia
git init -b main
```

---

### Caso 1: Esqueci um arquivo ou errei a mensagem do último commit (`git commit --amend`)

Um dos deslizes mais comuns é fazer um commit e perceber segundos depois que faltou um arquivo ou que houve um erro de digitação na mensagem.

Primeiro, simule o problema criando dois arquivos e commitando apenas um:

```bash
echo "conteudo 1" > arq1.txt
echo "conteudo 2" > arq2.txt
git add arq1.txt
git commit -m "feat: adiciona arquivos inicis"
```

Se rodar `git status`, verá `arq2.txt` como *untracked* (não rastreado).

Em vez de criar um commit extra com mensagem `"ops, esqueci o arq2"`, **anexe o arquivo ao último commit**:

```bash
# Adiciona o arquivo esquecido à Staging Area
git add arq2.txt

# Incorpora ao último commit mantendo a mesma mensagem (sem abrir editor)
git commit --amend --no-edit
```

Se além disso você também quiser **corrigir a mensagem** do último commit (como o typo `"inicis"`), basta passar `-m`:

```bash
git commit --amend -m "feat: adiciona arquivos iniciais"
```

Confira com `git log --oneline`: existirá apenas **um** commit limpo contendo ambos os arquivos!

> [!WARNING]
> Só use `git commit --amend` em commits **que ainda não foram enviados** (`git push`) para uma branch compartilhada, pois o `--amend` gera um novo hash e reescreve o histórico local.

---

### Caso 2: Quero descartar alterações locais ainda não adicionadas (`git restore`)

Imagine que você fez alterações experimentais em `arq1.txt`, ainda **não** rodou `git add` e decidiu jogar fora essas mudanças para voltar ao estado do último commit:

```bash
# Simula uma edição indesejada em arq1.txt
echo "teste quebrado" >> arq1.txt
git status
```

Para descartar a modificação no Working Directory:

```bash
git restore arq1.txt
```

> [!CAUTION]
> `git restore <arquivo>` **descarta permanentemente** as edições não salvas em commit daquele arquivo. Não é possível recuperá-las pelo Git depois de descartadas!

---

### Caso 3: Adicionei um arquivo por engano na Staging Area (`git restore --staged`)

Agora imagine que você modificou `arq2.txt`, rodou `git add arq2.txt` por impulso, mas percebeu que ainda não quer incluí-lo no próximo commit:

```bash
echo "rascunho em andamento" >> arq2.txt
git add arq2.txt
git status
```

Para retirar o arquivo da Staging Area **sem perder as edições no disco**:

```bash
git restore --staged arq2.txt
git status
```

O arquivo volta ao estado `modified` no Working Directory — seu código continua intacto, apenas fora da caixa do próximo commit.

---

### Caso 4: Quero voltar commits locais (`git reset`)

Vamos criar dois commits locais extras para praticar o `git reset`:

```bash
echo "linha A" >> arq1.txt
git add arq1.txt
git commit -m "feat: adiciona linha A"

echo "linha B" >> arq1.txt
git add arq1.txt
git commit -m "feat: adiciona linha B"

git log --oneline
```

Saída parecida com:

```console
c4d9e12 (HEAD -> main) feat: adiciona linha B
9b7a3f1 feat: adiciona linha A
3f12a8c feat: adiciona arquivos iniciais
```

O comando `git reset` move o ponteiro da branch atual para um commit anterior (ex.: `HEAD~1`, que significa "1 commit atrás"). O que acontece com seus arquivos depende do modo escolhido:

| Modo | Move o ponteiro (`HEAD`)? | Mantém na Staging Area? | Mantém no Working Directory? | Quando usar |
| :--- | :---: | :---: | :---: | :--- |
| `--soft` | Sim | **Sim** | **Sim** | Desfazer o commit e recommitar rapidamente (ex.: ajustar arquivos/mensagem). |
| `--mixed` *(padrão)* | Sim | Não | **Sim** | Desfazer o commit e escolher de novo o que vai para o `git add`. |
| `--hard` | Sim | Não | **Não (apaga)** | Descartar totalmente commits locais e alterações do diretório. |

Teste primeiro o modo seguro `--soft`:

```bash
git reset --soft HEAD~1
git status
```

Repare que o commit `feat: adiciona linha B` saiu do `git log`, mas a alteração em `arq1.txt` continua pronta na Staging Area. Vamos refazer o commit para continuar para os próximos casos:

```bash
git commit -m "feat: adiciona linha B"
```

> [!CAUTION]
> **Cuidado com `git reset --hard`!** Ele apaga alterações não commitadas do Working Directory de forma irreversível e remove commits da linha visível da branch. Nunca use `reset` para reescrever commits que já foram enviados a uma branch compartilhada com a equipe.

---

### Caso 5: Já fiz `git push` e preciso desfazer em branch compartilhada (`git revert`)

Quando um commit **já foi publicado** na `main` ou em uma branch compartilhada, você **não** deve apagá-lo com `git reset`. Em vez disso, use `git revert`, que cria um **novo commit** aplicando exatamente o inverso das mudanças — preservando o histórico de toda a equipe.

Primeiro, veja o hash do commit mais recente (`feat: adiciona linha B`):

```bash
git log --oneline
```

Agora reverta esse commit usando `--no-edit` (ou sem `--no-edit` para editar a mensagem):

```bash
git revert HEAD --no-edit
git log --oneline
```

Saída esperada:

```console
e81b50a (HEAD -> main) Revert "feat: adiciona linha B"
c4d9e12 feat: adiciona linha B
9b7a3f1 feat: adiciona linha A
3f12a8c feat: adiciona arquivos iniciais
```

Se precisar reverter um commit mais antigo específico, informe o hash dele: `git revert 9b7a3f1`.

---

### Caso 6: Fiz `reset --hard` e perdi um commit — resgatando com `git reflog`

O **`git reflog`** (Reference Log) é a "caixa-preta" do seu repositório local: ele registra cada movimento do ponteiro `HEAD` (commits, resets, rebases, trocas de branch) normalmente pelos últimos 90 dias.

Vamos simular um "desastre" controlado com `reset --hard` e resgatar o commit logo em seguida:

```bash
# Simula um reset --hard acidental voltando 2 commits
git reset --hard HEAD~2
git log --oneline
```

Os dois commits mais recentes sumiram do `git log`! Agora abra a caixa-preta:

```bash
git reflog
```

Saída parecida com:

```console
9b7a3f1 (HEAD -> main) HEAD@{0}: reset: moving to HEAD~2
e81b50a HEAD@{1}: revert: Revert "feat: adiciona linha B"
c4d9e12 HEAD@{2}: commit: feat: adiciona linha B
9b7a3f1 (HEAD -> main) HEAD@{3}: reset: moving to HEAD~1
```

Identifique o hash (ou `HEAD@{1}`) do estado imediatamente anterior ao acidente (`e81b50a`) e restaure a branch para ele:

```bash
git reset --hard HEAD@{1}
git log --oneline
```

Pronto! Seu histórico voltou exatamente como estava antes do susto.

> [!TIP]
> O `git reflog` só consegue recuperar o que **já foi commitado** (ou guardado no stash). Ele não recupera alterações que nunca foram commitadas e foram descartadas com `git restore` ou `git reset --hard`.

---

## 🔧 Resolução de Problemas Comuns

| Sintoma | Causa provável | Como resolver |
| :--- | :--- | :--- |
| `git revert` parou com conflito | Um commit posterior alterou a mesma linha que o commit revertido | Resolva o conflito no arquivo, rode `git add <arquivo>` e finalize com `git revert --continue` (ou cancele com `git revert --abort`). |
| Abriu o editor Vim inesperadamente no `git commit --amend` ou `git revert` | Falta da flag `--no-edit` ou `-m` | Pressione `Esc`, digite `:wq` e `Enter` para salvar e sair (ou `:q!` para sair sem salvar). |
| `git push` rejeitado após `--amend` ou `reset` | O histórico local divergiu do remoto | Em branch **exclusivamente sua**, use `git push --force-with-lease`. Em branch compartilhada, prefira `git revert`. |

---

## 🧠 Desafio de Fixação

**Cenário:** Você fez um commit que introduziu um bug e já executou `git push origin main` para o repositório compartilhado da empresa. Outras pessoas da equipe já baixaram esse commit. Qual comando você deve usar para desfazer a alteração com segurança?

- [ ] **Opção A:** `git reset --hard HEAD~1` seguido de `git push --force`.
- [ ] **Opção B:** `git commit --amend -m "remove bug"`.
- [ ] **Opção C:** `git revert <hash-do-commit>` seguido de `git push origin main`.

<details>
<summary>Ver resposta</summary>

**Resposta correta: Opção C!**

`git revert` desfaz as alterações criando um novo commit inverso, sem reescrever o histórico já baixado pela equipe. Reescrever a `main` compartilhada com `reset --hard` e `push --force` quebra o repositório local dos colegas.

</details>

---

## ✅ Checklist de Conclusão

- [ ] Pratiquei `git commit --amend --no-edit` e `--amend -m` em um commit local
- [ ] Descartei alterações não adicionadas com `git restore <arquivo>`
- [ ] Retirei um arquivo da Staging Area mantendo as edições com `git restore --staged <arquivo>`
- [ ] Entendi a diferença entre `git reset --soft`, `--mixed` e `--hard`
- [ ] Desfiz um commit preservando o histórico com `git revert`
- [ ] Recuperei um commit após `reset --hard` usando `git reflog`

---

## 🔗 Referências

- [Documentação oficial do Git — `git-restore`](https://git-scm.com/docs/git-restore)
- [Documentação oficial do Git — `git-reset`](https://git-scm.com/docs/git-reset)
- [Documentação oficial do Git — `git-revert`](https://git-scm.com/docs/git-revert)
- [Documentação oficial do Git — `git-reflog`](https://git-scm.com/docs/git-reflog)

---

[⬅️ Anterior: Guia 03 — Conflitos de Merge](./guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 05 — Histórico Limpo com Rebase ➡️](./guia-05-mantendo-o-historico-limpo-com-rebase.md)
