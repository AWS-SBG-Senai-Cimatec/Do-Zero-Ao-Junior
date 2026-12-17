# Guia 06: Pausando e Resgatando Trabalho com Git Stash

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Guias Práticos](./README.md)

Sabe quando você está no meio de uma implementação complexa, o código ainda nem compila e, de repente, chega uma mensagem urgente: *"Caiu uma funcionalidade em produção, precisamos de um hotfix agora!"*?

Você não quer fazer um commit de código quebrado, mas também não quer perder o progresso que já escreveu. É exatamente para essa **troca urgente de contexto** que existe o **`git stash`**: uma "gaveta temporária" onde você guarda suas alterações em andamento, limpa a mesa para resolver a emergência e depois resgata tudo exatamente de onde parou.

---

## 🎬 Cenário, Objetivos e Pré-requisitos

**Cenário:** Você está desenvolvendo uma nova funcionalidade na branch `feature/autenticacao` com alterações ainda inacabadas em `app.js`. Surge um bug crítico na `main`. Você precisará guardar o trabalho incompleto no stash, corrigir o bug em `fix/bug-urgente`, integrar a correção na `main` e, em seguida, voltar à sua branch e resgatar o trabalho pausado.

**Ao final deste guia, você será capaz de:**
- Guardar trabalho em andamento com descrição clara usando `git stash push -m` (e `-u` para incluir arquivos novos).
- Inspecionar itens salvos na pilha com `git stash list` e `git stash show -p`.
- Resgatar trabalho com `git stash pop` ou `git stash apply`, sabendo o que fazer se ocorrer conflito.
- Remover um stash específico com `git stash drop` sem apagar todos os outros.

**Pré-requisitos:**
- Ter concluído os [Guias 01](./guia-01-iniciando-seu-primeiro-repositorio.md) e [02](./guia-02-fluxo-de-trabalho-com-feature-branches.md).
- Leituras recomendadas de apoio:
  - [Zonas e Ciclo de Vida de Arquivos](../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)
  - [Comando `git stash`](../comandos/historico-e-ajustes/04-git-stash.md)

---

## 🗺️ Visão Geral do Fluxo

```mermaid
sequenceDiagram
    participant Dev as Você (Terminal)
    participant Feat as feature/autenticacao
    participant Stash as Pilha git stash
    participant Fix as main / fix/bug-urgente

    Dev->>Feat: Edita app.js (trabalho incompleto)
    Dev->>Stash: git stash push -m "wip: login"
    Note over Feat: Working tree limpo!
    Dev->>Fix: git switch main + switch -c fix/bug-urgente
    Dev->>Fix: Corrige bug, commita e mescla na main
    Dev->>Feat: git switch feature/autenticacao
    Stash-->>Feat: git stash pop (resgata edições)
```

---

## 🚀 Passo a Passo Prático

> [!NOTE]
> Os comandos abaixo funcionam nativamente no **Git Bash (Windows)**, **Linux** e **macOS**. No Windows PowerShell 5.1, execute um comando por linha (sem `&&`) e prefira `Set-Content` / `Add-Content` com `-Encoding UTF8`.

### 1. Preparando o repositório de teste

Crie a pasta do laboratório, inicialize o repositório na branch `main` e faça o commit inicial de `app.js`:

```bash
# 1. Cria a pasta do laboratório e entra nela
mkdir lab-git-stash
cd lab-git-stash

# 2. Inicializa o repositório Git na branch main
git init -b main

# 3. Cria o arquivo base do projeto e realiza o commit inicial
echo "console.log('Sistema Online');" > app.js
git add app.js
git commit -m "chore: inicializa projeto com app.js"
```

> [!TIP]
> **Verificação:** execute `git log --oneline`. Você deve ver o commit `chore: inicializa projeto com app.js` na branch `main`.

---

### 2. Simulando o trabalho incompleto que ainda não funciona

Crie a branch da sua funcionalidade com `git switch -c` e comece uma alteração inacabada em `app.js`:

```bash
# 1. Cria e entra na branch da nova funcionalidade
git switch -c feature/autenticacao

# 2. Modifica app.js simulando uma implementação incompleta
echo "console.log('Nova funcionalidade de login em andamento...');" >> app.js
```

> [!TIP]
> **Verificação:** execute `git status`. Observe que `app.js` aparece como `modified`, mas o código ainda está incompleto e não deve ser commitado.

---

### 3. Guardando o trabalho incompleto (`git stash push`)

Surgiu o bug urgente! Guarde suas alterações na pilha do stash com uma mensagem descritiva:

```bash
git stash push -m "wip: implementacao do login incompleta"
```

> [!IMPORTANT]
> **Atenção a arquivos novos (*untracked*):** por padrão, o `git stash` guarda **apenas arquivos já rastreados** (modificados ou na Staging Area) e **ignora arquivos novos** que nunca receberam `git add`.
>
> Se você também criou arquivos novos e quer guardá-los junto no stash, adicione a flag `-u` (`--include-untracked`):
> ```bash
> git stash push -u -m "wip: implementacao do login com novos arquivos"
> ```

> [!TIP]
> **Verificação:** execute `git status` e `git stash list`. O diretório estará limpo (`nothing to commit, working tree clean`) e o item aparecerá listado como `stash@{0}: On feature/autenticacao: wip: implementacao do login incompleta`.

Você também pode inspecionar o diff exato do que ficou guardado antes de restaurar:

```bash
git stash show -p
```

---

### 4. Corrigindo o bug urgente em outra branch

Com a mesa limpa, troque de contexto com segurança para resolver a emergência:

```bash
# 1. Volta para a branch main
git switch main

# 2. Cria a branch para a correção urgente
git switch -c fix/bug-urgente

# 3. Aplica a correção no arquivo e faz o commit
echo "console.log('Bug critico corrigido!');" >> app.js
git add app.js
git commit -m "fix: resolve erro critico de execucao"

# 4. Integra a correção na main e remove a branch de hotfix
git switch main
git merge fix/bug-urgente
git branch -d fix/bug-urgente
```

> [!TIP]
> **Verificação:** execute `git log --oneline` na `main`. Você verá o commit `fix: resolve erro critico de execucao` integrado com sucesso.

---

### 5. Voltando e resgatando o trabalho (`git stash pop`)

Com o incêndio apagado, volte para a sua branch original e resgate o progresso guardado:

```bash
# 1. Retorna para a branch da funcionalidade
git switch feature/autenticacao

# 2. Resgata as alterações mais recentes e remove o item da pilha
git stash pop
```

> [!TIP]
> **Verificação:** execute `git status` e `git diff`. O arquivo `app.js` voltou ao estado modificado exatamente como você o deixou antes da emergência!

> [!WARNING]
> **E se o `git stash pop` gerar conflito?**  
> Se você aplicar o stash sobre uma branch que alterou as mesmas linhas de `app.js`, o Git aplica o que consegue, marca os conflitos (`<<<<<<<` / `=======` / `>>>>>>>`) e **não remove o item da pilha do stash** por segurança!  
> Nesse caso: resolva o conflito no arquivo, salve, e depois remova manualmente o stash já aplicado com `git stash drop stash@{0}`.

---

## 🛠️ Comandos de Apoio e Gerenciamento

| Comando | Descrição / Quando usar |
| :--- | :--- |
| `git stash push -m "msg"` | Salva alterações rastreadas no stash com uma mensagem descritiva. |
| `git stash push -u -m "msg"` | Salva alterações rastreadas **e arquivos novos (*untracked*)** no stash. |
| `git stash list` | Lista todos os rascunhos salvos na pilha (`stash@{0}`, `stash@{1}`, ...). |
| `git stash show -p` | Mostra o diff detalhado (linha a linha) do stash mais recente. |
| `git stash pop` | Restaura o stash mais recente e o remove da pilha (se não houver conflito). |
| `git stash apply stash@{0}` | Restaura o stash indicado, mas **mantém uma cópia** na pilha. |
| `git stash drop stash@{0}` | Remove **apenas** o item especificado da pilha (muito mais seguro que `clear`). |
| `git stash clear` | Apaga **todos** os itens armazenados no stash de uma só vez — use com cautela! |

---

## 🔧 Resolução de Problemas Comuns

| Sintoma | Causa provável | Como resolver |
| :--- | :--- | :--- |
| Criei um arquivo novo (`login.js`), rodei `git stash`, mas o arquivo continuou solto na pasta | `git stash` ignora arquivos *untracked* por padrão | Use `git stash push -u -m "descricao"` para incluir arquivos novos. |
| `git stash pop` deu conflito e o item continua aparecendo em `git stash list` | O Git preserva o stash em caso de conflito para evitar perda de dados | Resolva os marcadores de conflito no arquivo e depois execute `git stash drop stash@{0}`. |
| Apliquei o stash na branch errada | Esqueceu de rodar `git switch feature/...` antes do `pop` | Descarte as edições com `git restore .` (se era só o stash) ou guarde de novo com `git stash push -u`, troque para a branch certa e rode `git stash pop`. |

---

## 🧠 Desafio de Fixação

**Cenário:** Você criou um arquivo novo chamado `validator.js` (que nunca recebeu `git add`) e modificou `app.js`. Precisa trocar de branch urgentemente e quer guardar **ambos** os arquivos no stash. Qual comando resolve isso de uma vez?

- [ ] **Opção A:** `git stash push -m "wip: validator"`
- [ ] **Opção B:** `git stash push -u -m "wip: validator"`
- [ ] **Opção C:** `git stash clear`

<details>
<summary>Ver resposta</summary>

**Resposta correta: Opção B!**

A flag `-u` (`--include-untracked`) garante que arquivos novos ainda não rastreados pelo Git (como `validator.js`) também sejam guardados no stash junto com os arquivos modificados.

</details>

---

## ✅ Checklist de Conclusão

- [ ] Criei o laboratório com `git init -b main` e um commit inicial de `app.js`
- [ ] Guardei alterações incompletas com `git stash push -m "..."` e confirmei o diretório limpo
- [ ] Entendi a necessidade da flag `-u` para arquivos *untracked*
- [ ] Inspecionei o conteúdo salvo com `git stash list` e `git stash show -p`
- [ ] Troquei de branch com `git switch -c`, corrigi o bug e integrei na `main`
- [ ] Voltei para a feature branch e resgatei o progresso com `git stash pop`
- [ ] Sei a diferença entre `pop`, `apply`, `drop` e `clear`, e como agir em caso de conflito

---

## 🔗 Referências

- [Documentação oficial do Git — `git-stash`](https://git-scm.com/docs/git-stash)
- [Pro Git — Stashing and Cleaning](https://git-scm.com/book/en/v2/Git-Tools-Stashing-and-Cleaning)

---

[⬅️ Anterior: Guia 05 — Histórico Limpo com Rebase](./guia-05-mantendo-o-historico-limpo-com-rebase.md) | [📚 Índice de Guias](./README.md) | [Próximo: Trilha GitHub ➡️](../../github/README.md)
