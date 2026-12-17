# 02. git diff — Comparação de Código e Alterações

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Revisão](./README.md)

## 🎯 O que faz

O `git diff` é a ferramenta de comparação linha por linha do Git. Ele destaca exatamente quais linhas foram adicionadas (`+`) ou removidas (`-`) entre o diretório de trabalho (*working directory*), a área de preparação (*staging area*), commits anteriores ou diferentes [branches](../ramificacao/README.md).

> [!NOTE]
> **Na analogia do auditor de documentos:** o `git diff` coloca duas versões do mesmo documento lado a lado e marca em vermelho o que foi apagado e em verde o que foi acrescentado, permitindo revisar cada detalhe antes de assinar.

---

## 🗺️ O que Cada Variação de `git diff` Compara

```mermaid
flowchart LR
    HEAD["Último Commit<br/>(HEAD)"]
    STAGE["Staging Area<br/>(git add)"]
    WD["Working Directory<br/>(Arquivos editados)"]

    HEAD <-->|"git diff --staged"| STAGE
    STAGE <-->|"git diff"| WD
    HEAD <-->|"git diff HEAD"| WD
```

---

## 📋 Sintaxe e Flags Essenciais

```bash
git diff [flags] [<origem> [<destino>]] [-- <caminho>...]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git diff` | Compara o **Working Directory** com a **Staging Area** (alterações ainda não preparadas com `git add`). | Para revisar o que você acabou de editar antes de dar `git add`. |
| `--staged` / `--cached` | Compara a **Staging Area** com o **último commit (`HEAD`)**. | Para revisar exatamente o que vai entrar no próximo `git commit`. |
| `git diff HEAD` | Compara o **Working Directory** inteiro (preparado + não preparado) com o **último commit (`HEAD`)**. | Para ver todas as mudanças locais desde o último commit. |
| `--stat` | Exibe apenas o resumo de arquivos alterados e contagem de linhas. | Para medir o tamanho da alteração sem abrir o código completo. |
| `<branch1> <branch2>` | Compara o estado completo entre duas branches ou dois commits. | Para inspecionar diferenças antes de fazer um [merge](../ramificacao/03-git-merge.md). |
| `-- <caminho>` | Limita a comparação a um arquivo ou pasta específica. | Quando há muitos arquivos alterados e você quer focar em apenas um. |

---

## 💻 Exemplos Práticos e Saída Esperada

```bash
# Compara alterações NÃO preparadas (Working Directory vs. Staging Area)
git diff

# Compara alterações JÁ preparadas (Staging Area vs. último commit)
git diff --staged

# Compara tudo que mudou no Working Directory em relação ao último commit
git diff HEAD

# Exibe apenas o resumo estatístico de linhas alteradas por arquivo
git diff --stat

# Compara as diferenças entre as branches 'main' e 'feat/login'
git diff main feat/login

# Compara apenas um arquivo específico
git diff -- src/app.js
```

**Saída esperada no terminal (`git diff`):**

```console
diff --git a/src/app.js b/src/app.js
index 3a4b5c6..9d8e7f1 100644
--- a/src/app.js
+++ b/src/app.js
@@ -10,7 +10,8 @@ function saudar(nome) {
-  const mensagem = "Ola " + nome;
+  const mensagem = `Olá, ${nome}!`;
+  console.log(mensagem);
   return mensagem;
 }
```

**Como ler a saída do `git diff`:**
- `--- a/src/app.js` e `+++ b/src/app.js`: identificam a versão anterior (`a/`) e a versão nova (`b/`).
- `@@ -10,7 +10,8 @@`: cabeçalho do trecho (*hunk*) — indica que na versão anterior o trecho começa na linha `10` com `7` linhas de contexto, e na versão nova começa na linha `10` com `8` linhas.
- Linhas com `-`: foram **removidas** (normalmente em vermelho).
- Linhas com `+`: foram **adicionadas** (normalmente em verde).
- Linhas sem sinal: são linhas inalteradas exibidas apenas como contexto.

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Sempre rode `git diff --staged` antes do `git commit`:** essa verificação rápida evita commitar `console.log`, códigos temporários de debug, comentários soltos ou senhas esquecidas.

> [!IMPORTANT]
> **Por que `git diff` aparece vazio após `git add`?** Porque `git diff` sem flags compara o **Working Directory** com a **Staging Area**. Depois que você move as mudanças para a Staging Area com `git add`, os dois ficam iguais — use `git diff --staged` para visualizar o que está preparado.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-diff` (git-scm.com)](https://git-scm.com/docs/git-diff)
- [Zonas e Ciclo de Vida de Arquivos](../../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)
- [`git status` — Inspeção do Estado do Repositório](../fluxo-basico/03-git-status.md)

---

[⬅️ Anterior: 01. git log](./01-git-log.md) | [📚 Índice da Categoria](./README.md) | [Próximo: 03. git show ➡️](./03-git-show.md)
