# 05. git commit — Registro de Snapshots no Histórico

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Fluxo Básico](./README.md)

## 🎯 O que faz

O `git commit` grava permanentemente o conjunto de alterações que está na *staging area* no histórico do repositório local. Cada commit gera um identificador criptográfico único (*hash* SHA-1), registra autor, data e mensagem, e funciona como um ponto seguro de restauração do projeto.

> [!NOTE]
> **Na analogia do fotógrafo:** dar `git commit` é colar definitivamente as fotos selecionadas no álbum oficial e escrever uma legenda clara explicando o que mudou naquela etapa.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git commit [flags] [-m "<mensagem>"] [<caminho>...]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git commit` | Abre o editor de texto configurado (VS Code, Vim, Nano) para escrever a mensagem. | Para mensagens mais completas com título e corpo explicativo. |
| `-m "<mensagem>"` | Informa a mensagem do commit diretamente no terminal (flag **opcional**). | Para commits rápidos com mensagem curta em uma linha. |
| `-a` / `--all` | Prepara automaticamente arquivos **já rastreados** (modificados/excluídos) e faz o commit em um só passo. | Atalho para pular o `git add` quando você só alterou arquivos existentes (não inclui arquivos *untracked*). |
| `--amend` | Substitui o último commit local pelo novo estado ou nova mensagem. | Para corrigir erro de digitação na mensagem ou incluir um arquivo esquecido no último commit. |
| `--no-edit` | Usado com `--amend` para adicionar alterações ao último commit mantendo a mensagem original. | Para incluir pequenos ajustes sem reescrever a descrição. |

---

## 💻 Exemplos Práticos e Saída Esperada

```bash
# Abre o editor padrão configurado para redigir uma mensagem detalhada
git commit

# Grava um commit rápido com mensagem direta no terminal
git commit -m "docs: adiciona guia do git-commit"

# Atalho para preparar arquivos rastreados modificados e commitar de uma vez
git commit -am "fix: corrige pequeno erro de digitacao"

# Adiciona um arquivo esquecido ao último commit sem alterar a mensagem
git add arquivo-esquecido.md
git commit --amend --no-edit
```

**Saída esperada no terminal:**

```console
[main 3b7e5d1] docs: adiciona guia do git-commit
 1 file changed, 45 insertions(+)
 create mode 100644 guia.md
```

O Git confirma a criação do commit na branch `main` exibindo o hash reduzido (`3b7e5d1`), a mensagem informada e o resumo de arquivos e linhas alteradas.

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Adote Conventional Commits:** use prefixos claros como `feat:`, `fix:`, `docs:`, `refactor:` e `test:` para manter o histórico legível e padronizado. Evite mensagens vagas como `"ajustes"` ou `"update"`.

> [!IMPORTANT]
> **`git commit -a` não inclui arquivos novos (*untracked*):** se você criou um arquivo novo no projeto, precisa rodar `git add <arquivo>` pelo menos uma vez para que o Git passe a rastreá-lo antes de usar `-a`.

> [!CAUTION]
> **Nunca use `--amend` em commits já enviados (`git push`) para branches compartilhadas:** o `--amend` cria um novo hash e reescreve o histórico, causando divergência e conflitos para o restante da equipe.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-commit` (git-scm.com)](https://git-scm.com/docs/git-commit)
- [Anatomia de um Commit e Conventional Commits](../../conceitos/05-anatomia-de-um-commit-e-conventional-commits.md)
- [Guia 01: Iniciando seu Primeiro Repositório](../../guias/guia-01-iniciando-seu-primeiro-repositorio.md)

---

[⬅️ Anterior: 04. git add](./04-git-add.md) | [📚 Índice da Categoria](./README.md) | [Próximo: Revisão ➡️](../revisao/README.md)
