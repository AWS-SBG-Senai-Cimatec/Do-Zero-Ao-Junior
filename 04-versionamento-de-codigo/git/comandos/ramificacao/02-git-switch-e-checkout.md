# 02. git switch e git checkout — Navegação Moderna e Legada

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Ramificação](./README.md)

## 🎯 O que faz

Os comandos `git switch` (moderno) e `git checkout` (legado) alternam o seu diretório de trabalho de uma branch para outra, atualizando os arquivos da pasta para refletir o estado do commit apontado por aquela branch.

> [!NOTE]
> **Por que o `git checkout` foi dividido?** Historicamente, o `git checkout` acumulava duas responsabilidades bem diferentes — **trocar de branch** e **descartar alterações em arquivos** — o que causava confusão e acidentes frequentes. A partir do Git 2.23, essas funções foram separadas em dois comandos mais claros e seguros:
> - **`git switch`**: focado exclusivamente em **trocar e criar branches**.
> - [**`git restore`**](../historico-e-ajustes/01-git-restore.md): focado exclusivamente em **restaurar arquivos** no diretório de trabalho ou na *staging area*.

> [!NOTE]
> **Na analogia do livro:** rodar `git switch` é guardar a folha de rascunho atual na gaveta e colocar outra folha sobre a mesa para continuar escrevendo.

---

## 📋 Sintaxe e Flags Essenciais

```bash
# Forma moderna (recomendada)
git switch [flags] <branch>

# Forma legada (ainda suportada)
git checkout [flags] <branch>
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git switch <branch>` | Alterna para uma branch já existente. | Ao mudar de tarefa no dia a dia. |
| `git switch -c <nova-branch>` | Cria uma nova branch e já alterna imediatamente para ela. | Ao iniciar uma nova funcionalidade ou correção. |
| `git switch -` | Volta rapidamente para a **última branch** em que você estava. | Para alternar rápido entre duas branches (como `cd -` no terminal). |
| `git switch --detach <commit>` | Posiciona o `HEAD` diretamente em um commit antigo (modo *detached HEAD*). | Para testar ou inspecionar o projeto em um ponto passado do histórico. |
| `git checkout <branch>` | Forma legada equivalente a `git switch <branch>`. | Ao manter scripts antigos ou ler tutoriais mais velhos. |
| `git checkout -b <nova-branch>` | Forma legada equivalente a `git switch -c <nova-branch>`. | Equivalente clássico de criação + troca em um passo. |

### Comparativo: `git switch` vs. `git checkout`

| Tarefa | Comando Moderno (Recomendado) | Comando Legado |
| :--- | :--- | :--- |
| Trocar para branch existente | `git switch <branch>` | `git checkout <branch>` |
| Criar e entrar em nova branch | `git switch -c <nova-branch>` | `git checkout -b <nova-branch>` |
| Voltar para a branch anterior | `git switch -` | `git checkout -` |
| Inspecionar um commit antigo (*detached HEAD*) | `git switch --detach <hash>` | `git checkout <hash>` |
| Descartar alterações de um arquivo | `git restore <arquivo>` | `git checkout -- <arquivo>` |

---

## 💻 Exemplos Práticos e Saída Esperada

```bash
# Transição moderna: muda para uma branch existente
git switch nome-da-branch

# Cria uma nova branch e já entra nela
git switch -c feat/novo-botao

# Volta instantaneamente para a branch anterior
git switch -

# Inspeciona um commit antigo sem criar branch (detached HEAD)
git switch --detach 8a2f1b4

# Formas legadas equivalentes (ainda comuns em projetos antigos)
git checkout nome-da-branch
git checkout -b feat/novo-botao
```

**Saída esperada ao trocar de branch:**

```console
Switched to branch 'nome-da-branch'
```

**Saída esperada ao criar e entrar em uma nova branch:**

```console
Switched to a new branch 'feat/novo-botao'
```

**Saída esperada ao entrar em modo *detached HEAD* (`git switch --detach 8a2f1b4`):**

```console
HEAD is now at 8a2f1b4 fix: valida email vazio no formulario de cadastro
```

### 🔍 Explicação Palavra a Palavra

- **`switch`**: Significa **alternar** ou **trocar**. É o comando moderno e focado apenas em navegação entre branches.
- **`-c`** *(create)*: Cria a branch informada e já move sua sessão de trabalho para ela.
- **`-`** *(hífen)*: Atalho para "a branch em que eu estava imediatamente antes".
- **`--detach`**: Desconecta o ponteiro `HEAD` de uma branch, apontando diretamente para um commit específico para leitura/teste.
- **`checkout`**: Comando clássico que significa **registrar entrada/saída**. Continua funcionando, mas prefira `switch` (para branches) e `restore` (para arquivos).
- **`-b`** *(branch)*: Parâmetro do `checkout` legado equivalente ao `-c` do `switch`.

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Prefira `git switch` no dia a dia:** ele protege você contra descartar alterações de arquivo por engano, pois não aceita caminhos de arquivo como o `git checkout` fazia.

> [!WARNING]
> **Verifique alterações não commitadas antes de trocar:** se houver modificações locais que conflitam com a branch de destino, o Git bloqueará o `switch`. Faça commit das alterações ou guarde-as temporariamente com [`git stash`](../historico-e-ajustes/04-git-stash.md).

> [!IMPORTANT]
> **Saindo de um *detached HEAD*:** se você entrou em um commit antigo com `--detach` e quiser voltar ao normal, basta rodar `git switch main` (ou criar uma branch a partir dali com `git switch -c nova-branch` se tiver feito commits que deseja manter).

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-switch` (git-scm.com)](https://git-scm.com/docs/git-switch)
- [Documentação oficial: `git-checkout` (git-scm.com)](https://git-scm.com/docs/git-checkout)
- [Branches e Ponteiros (`HEAD`)](../../conceitos/06-branches-e-ponteiros-head.md)
- [`git restore` — Restauração de Arquivos](../historico-e-ajustes/01-git-restore.md)

---

[⬅️ Anterior: 01. git branch](./01-git-branch.md) | [📚 Índice da Categoria](./README.md) | [Próximo: 03. git merge ➡️](./03-git-merge.md)
