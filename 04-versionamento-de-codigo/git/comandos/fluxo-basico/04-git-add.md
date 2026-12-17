# 04. git add — Preparação de Alterações (Staging Area)

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Fluxo Básico](./README.md)

## 🎯 O que faz

O `git add` copia as alterações feitas nos seus arquivos do diretório de trabalho (*working directory*) para a área de preparação (*staging area*, também chamada de *index*). É nessa etapa que você escolhe exatamente o que vai entrar no próximo [commit](./05-git-commit.md).

> [!NOTE]
> **Na analogia do fotógrafo:** o `git add` é o ato de separar as melhores fotos na mesa de seleção antes de colá-las no álbum oficial. Se você editar uma foto depois de colocá-la na mesa, precisa rodar `git add` novamente para atualizar a versão selecionada.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git add [flags] [<caminho>...]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git add <arquivo>` | Prepara um arquivo específico. | Quando alterou vários arquivos, mas quer incluir apenas um no commit. |
| `git add .` | Prepara todas as alterações (novos, modificados e excluídos) do diretório atual e subpastas. | Para adicionar rapidamente todo o trabalho da pasta atual. |
| `-A` / `--all` | Prepara todas as alterações de **todo o repositório**, independente da subpasta onde você está. | Quando está em uma subpasta e quer incluir mudanças do repositório inteiro. |
| `-u` / `--update` | Prepara apenas arquivos já rastreados (modificados e excluídos), ignorando novos (*untracked*). | Ao refatorar código existente sem incluir arquivos de rascunho novos. |
| `-p` / `--patch` | Abre o modo interativo para aprovar ou pular trechos específicos (*hunks*) dentro de um arquivo. | Para revisar linha por linha e montar commits atômicos. |

---

## 💻 Exemplos Práticos e Saída Esperada

```bash
# Prepara apenas o arquivo 'README.md'
git add README.md

# Prepara todas as modificações da pasta atual e subpastas
git add .

# Prepara todas as alterações de todo o repositório (novos, modificados e excluídos)
git add -A

# Seleciona interativamente os blocos de código que deseja adicionar
git add -p
```

**Saída esperada no terminal:**

```console
$ git add README.md
(nenhuma mensagem é exibida em caso de sucesso)
```

O `git add` é silencioso por padrão quando executado com sucesso. Para confirmar que os arquivos foram movidos para a *staging area*, execute [`git status`](./03-git-status.md).

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Construa commits atômicos com `-p`:** se você editou duas coisas diferentes no mesmo arquivo, use `git add -p` para incluir apenas os trechos relacionados a uma tarefa por vez.

> [!IMPORTANT]
> **Use `.gitignore` para proteger o repositório:** arquivos listados no `.gitignore` (como `.env`, `node_modules/`, logs e artefatos de build) são automaticamente ignorados pelo `git add .` e `git add -A`. Saiba como configurar em [O Arquivo `.gitignore`](../../conceitos/08-o-arquivo-gitignore.md).

> [!WARNING]
> **Confira antes de adicionar tudo:** evite executar `git add .` ou `git add -A` sem rodar `git status` antes — isso previne o envio acidental de senhas, chaves de API ou arquivos temporários do sistema.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-add` (git-scm.com)](https://git-scm.com/docs/git-add)
- [Zonas e Ciclo de Vida de Arquivos](../../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)
- [O Arquivo `.gitignore`](../../conceitos/08-o-arquivo-gitignore.md)
- [`git restore` — Removendo arquivos da Staging Area](../historico-e-ajustes/01-git-restore.md)

---

[⬅️ Anterior: 03. git status](./03-git-status.md) | [📚 Índice da Categoria](./README.md) | [Próximo: 05. git commit ➡️](./05-git-commit.md)
