# 01. git branch — Listando, Criando, Renomeando e Excluindo Branches

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Ramificação](./README.md)

## 🎯 O que faz

O comando `git branch` gerencia as linhas paralelas de desenvolvimento do seu repositório. Com ele você visualiza quais branches existem localmente ou no remoto, cria novas ramificações a partir do commit atual, renomeia branches existentes e exclui ramos que já cumpriram seu papel.

> [!NOTE]
> **Na analogia do livro:** o `git branch` é o catálogo das suas folhas de rascunho — permite conferir quais rascunhos existem, abrir um novo, trocar o título na capa ou jogar fora um rascunho que já foi incorporado ao livro principal.

---

## 🗺️ Visualização: Branches são Ponteiros Leves

```mermaid
gitGraph
    commit id: "a1b2c3d"
    commit id: "b2c3d4e"
    branch feat/pagamentos
    checkout feat/pagamentos
    commit id: "c3d4e5f"
    checkout main
```

Criar uma branch não duplica arquivos em disco: o Git cria apenas um ponteiro leve apontando para um commit.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git branch [flags] [<nome-da-branch>]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git branch` | Lista apenas as branches locais (a ativa vem marcada com `*`). | Para conferir em qual branch você está trabalhando. |
| `-r` / `--remotes` | Lista apenas as branches de rastreamento remoto (`origin/...`). | Para ver quais branches existem no repositório remoto. |
| `-a` / `--all` | Lista todas as branches, locais e remotas. | Para ter uma visão completa do repositório. |
| `-v` / `-vv` | Exibe o último commit de cada branch (`-vv` mostra também a branch remota vinculada/*upstream*). | Para ver rapidamente qual commit está na ponta de cada branch e seu vínculo remoto. |
| `git branch <nome>` | Cria uma nova branch sem mudar para ela. | Quando quer criar a branch mas continuar trabalhando na atual. |
| `-m <novo-nome>` | Renomeia a branch **atual**. | Para corrigir o nome da branch onde você está. |
| `-m <antigo> <novo>` | Renomeia uma branch específica sem precisar mudar para ela. | Para renomear outra branch local rapidamente. |
| `-d <nome>` | Exclui a branch com segurança (**impede a exclusão se houver commits ainda não mesclados**). | Para limpar branches de features já integradas via merge. |
| `-D <nome>` | Força a exclusão imediata da branch, mesmo com commits não mesclados. | Para descartar definitivamente um experimento abandonado. |

---

## 💻 Exemplos Práticos e Saída Esperada

### Listar branches locais, remotas e detalhadas

```bash
# Lista apenas as branches locais
git branch

# Lista todas as branches (locais e remotas)
git branch -a

# Lista branches com último commit e vínculo remoto (upstream)
git branch -vv
```

**Saída esperada (`git branch`):**

```console
  develop
  main
* minha-feature
```

*(O asterisco `*` indica a branch ativa no momento.)*

**Saída esperada (`git branch -a`):**

```console
  develop
  main
* minha-feature
  remotes/origin/HEAD -> origin/main
  remotes/origin/develop
  remotes/origin/main
  remotes/origin/minha-feature
```

**Saída esperada (`git branch -vv`):**

```console
  develop       9c4a1e2 [origin/develop] feat: configura rotas iniciais
  main          3b7e5d1 [origin/main] docs: atualiza README
* minha-feature a1b2c3d [origin/minha-feature: ahead 1] feat: cria tela de perfil
```

### Criar, renomear e excluir branches

```bash
# Cria uma nova branch sem mudar para ela
git branch minha-nova-feature

# Renomeia a branch atual
git branch -m novo-nome-da-branch

# Renomeia outra branch sem precisar trocar para ela
git branch -m nome-antigo nome-novo

# Exclui com segurança (bloqueia se houver commits não mesclados)
git branch -d nome-da-branch

# Força a exclusão mesmo que existam commits não mesclados
git branch -D experimento-descartado
```

**Saída esperada ao excluir (`git branch -d` / `-D`):**

```console
Deleted branch nome-da-branch (was a1b2c3d).
```

*(Os comandos de criação e renomeação não exibem texto no terminal em caso de sucesso.)*

### 🔍 Explicação Palavra a Palavra

- **`git`**: Executável da ferramenta que gerencia a versão do projeto.
- **`branch`**: Palavra em inglês para **ramificação** ou **linha de desenvolvimento**.
- **`-a`** *(all)*: Exibe **todas** as branches, locais e remotas.
- **`-r`** *(remotes)*: Exibe apenas as branches remotas rastreadas.
- **`-v` / `-vv`** *(verbose)*: Mostra informações extras (hash, mensagem e *upstream*).
- **`-m`** *(move)*: Renomeia uma branch (atual ou informada).
- **`-d`** *(delete)*: Exclusão **segura** — o Git verifica se todos os commits já foram mesclados antes de apagar.
- **`-D`** *(delete force)*: Atalho para `--delete --force` — exclui a branch sem validar se os commits foram mesclados.

---

## 🛡️ Boas Práticas e Cuidados

> [!WARNING]
> **Você não pode deletar a branch ativa:** se tentar rodar `git branch -d` ou `-D` na branch em que está posicionado (`*`), o Git retornará um erro (`Cannot delete branch ... checked out at ...`). Troque primeiro para outra branch (por exemplo, `git switch main`) antes de excluí-la.

> [!CAUTION]
> **Cuidado com `-D`:** use `git branch -D` apenas quando tiver certeza absoluta de que os commits exclusivos daquela branch podem ser descartados. No dia a dia, prefira sempre `-d`.

> [!TIP]
> **Nomes semânticos de branches:** adote prefixos claros como `feat/login`, `fix/validacao-cpf` ou `docs/guia-git` para facilitar a organização em equipe.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-branch` (git-scm.com)](https://git-scm.com/docs/git-branch)
- [Branches e Ponteiros (`HEAD`)](../../conceitos/06-branches-e-ponteiros-head.md)
- [Guia 02: Fluxo de Trabalho com Feature Branches](../../guias/guia-02-fluxo-de-trabalho-com-feature-branches.md)

---

[⬅️ Anterior: Índice da Categoria](./README.md) | [📚 Índice da Categoria](./README.md) | [Próximo: 02. git switch e checkout ➡️](./02-git-switch-e-checkout.md)
