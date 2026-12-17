# 01. git log — Visualização do Histórico de Commits

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Revisão](./README.md)

## 🎯 O que faz

O comando `git log` consulta a linha do tempo de alterações salvas no repositório. Ele lista os [commits](../fluxo-basico/05-git-commit.md) do mais recente para o mais antigo, exibindo hash, autor, data e mensagem de cada ponto da história — com opções poderosas para filtrar por autor, texto, arquivo ou visualizar o grafo de [branches](../ramificacao/README.md).

> [!NOTE]
> **Na analogia do auditor de documentos:** o `git log` é o livro de registros onde cada entrega da equipe está listada em ordem cronológica inversa, com data, responsável e resumo do que foi feito.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git log [flags] [<revisao>] [-- <caminho>]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `--oneline` | Exibe cada commit em uma única linha com hash curto e título. | Para ter uma visão rápida e limpa do histórico no dia a dia. |
| `-n <numero>` | Limita a listagem aos últimos `<numero>` commits. | Quando você só precisa conferir as últimas entregas. |
| `--graph` | Desenha um gráfico ASCII mostrando ramificações e mesclagens. | Para visualizar a evolução de várias branches em equipe. |
| `--all` | Inclui commits de **todas** as branches e tags, não apenas da branch atual. | Para enxergar o panorama completo do repositório. |
| `--decorate` | Destaca os ponteiros (`HEAD`, nomes de branches locais/remotas e tags). | Combinado com `--graph --oneline --all` para mapear onde cada branch está. |
| `--stat` | Lista os arquivos modificados e a quantidade de linhas inseridas/removidas em cada commit. | Para entender o impacto de cada commit sem ver o código inteiro. |
| `-p` / `--patch` | Exibe o *diff* completo das alterações de cada commit. | Para auditar exatamente o código alterado ao longo do histórico. |
| `--author="<nome>"` | Filtra apenas commits criados por um autor específico. | Para revisar as contribuições de uma pessoa da equipe. |
| `--grep="<texto>"` | Filtra commits cuja mensagem contenha o texto informado. | Para localizar rapidamente commits relacionados a um bug ou tarefa (ex.: `--grep="fix"`). |

---

## 💻 Exemplos Práticos e Saída Esperada

```bash
# Histórico resumido em uma linha por commit
git log --oneline

# Últimos 3 commits com detalhes completos
git log -n 3

# Visão completa em grafo de todas as branches com marcadores (clássico do dia a dia)
git log --oneline --graph --decorate --all

# Lista commits com resumo de arquivos alterados
git log --stat -n 2

# Busca commits de um autor ou por palavra-chave na mensagem
git log --author="Maria" --oneline
git log --grep="login" --oneline
```

**Saída esperada (`git log --oneline --graph --decorate --all`):**

```console
* 9f2c1a4 (HEAD -> main, origin/main) docs: atualiza guia de revisao
*   4d8e7b2 Merge branch 'feat/login' into main
|\
| * 7a1b3c9 (feat/login) feat: adiciona validacao de senha
| * 2c5d8e1 feat: cria formulario de login
|/
* 1a4f6b0 chore: estrutura inicial do projeto
```

**Saída esperada (`git log --stat -n 1`):**

```console
commit 9f2c1a4e8c3b1d7a6f0e2c4b9a8d1e3f5c7b2a10 (HEAD -> main, origin/main)
Author: Maria Silva <maria@exemplo.com>
Date:   Mon Mar 16 14:22:10 2026 -0300

    docs: atualiza guia de revisao

 revisao/01-git-log.md | 24 +++++++++++++++++++++---
 1 file changed, 21 insertions(+), 3 deletions(-)
```

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Use a combinação de ouro:** `git log --oneline --graph --decorate --all` oferece uma leitura visual clara e compacta de todo o repositório. Você pode até criar um atalho (*alias*) como `git lg` no seu `.gitconfig`.

> [!NOTE]
> **Paginação no terminal:** em históricos longos, o `git log` abre um paginador (`less`). Use `Enter` ou as setas para rolar, `/` para pesquisar e pressione `q` para sair e voltar ao prompt.

> [!WARNING]
> **Evite rodar `git log` puro em repositórios gigantes:** sem `-n` ou `--oneline`, a saída completa pode ter milhares de linhas e dificultar encontrar o que você precisa.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-log` (git-scm.com)](https://git-scm.com/docs/git-log)
- [Anatomia de um Commit e Conventional Commits](../../conceitos/05-anatomia-de-um-commit-e-conventional-commits.md)
- [`git show` — Inspeção Detalhada de Commits](./03-git-show.md)

---

[⬅️ Anterior: Índice da Categoria](./README.md) | [📚 Índice da Categoria](./README.md) | [Próximo: 02. git diff ➡️](./02-git-diff.md)
