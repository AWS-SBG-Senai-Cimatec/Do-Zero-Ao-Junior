# 03. git show — Inspeção Detalhada de Commits

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Revisão](./README.md)

## 🎯 O que faz

O comando `git show` exibe os detalhes completos de um único objeto no Git — normalmente um [commit](../fluxo-basico/05-git-commit.md) específico ou uma *tag*. Diferente do [`git log`](./01-git-log.md), que percorre vários commits na linha do tempo, o `git show` foca em um único ponto da história, exibindo seus metadados (hash, autor, data, mensagem) e o *diff* exato das alterações introduzidas.

> [!NOTE]
> **Na analogia do auditor de documentos:** se o `git log` é o índice de todas as revisões, o `git show` é abrir a pasta de uma revisão específica para conferir quem assinou, quando foi feita e cada linha que mudou naquele dia.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git show [flags] [<objeto>]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git show` / `git show HEAD` | Mostra os detalhes completos do último commit na branch atual. | Para conferir imediatamente o que acabou de ser commitado. |
| `git show <hash>` | Exibe os metadados e o *diff* do commit correspondente ao hash informado. | Ao investigar um commit específico encontrado no `git log`. |
| `--stat` | Exibe metadados e resumo de arquivos/linhas alteradas, sem o *diff* completo. | Para ter uma visão rápida do escopo de um commit grande. |
| `--name-only` | Exibe os metadados e apenas os nomes dos arquivos modificados. | Quando você só precisa saber quais arquivos foram tocados. |
| `<hash>:<caminho>` | Mostra o conteúdo de um arquivo específico exatamente como estava naquele commit. | Para consultar uma versão antiga de um arquivo sem trocar de branch. |

---

## 💻 Exemplos Práticos e Saída Esperada

```bash
# Exibe os detalhes e o código alterado no último commit realizado (HEAD)
git show

# Exibe as alterações de um commit específico informando o seu hash
git show 8a2f1b4

# Exibe apenas a lista de arquivos alterados em um commit
git show --name-only 8a2f1b4

# Consulta o conteúdo de um arquivo específico como estava no commit 8a2f1b4
git show 8a2f1b4:src/app.js
```

**Saída esperada no terminal (`git show 8a2f1b4`):**

```console
commit 8a2f1b4d9c0e3f7a1b2c4d5e6f7a8b9c0d1e2f3a
Author: Carlos Mendes <carlos@exemplo.com>
Date:   Fri Mar 13 10:15:42 2026 -0300

    fix: valida email vazio no formulario de cadastro

diff --git a/src/validacao.js b/src/validacao.js
index 4c1e2a9..7b3f8d2 100644
--- a/src/validacao.js
+++ b/src/validacao.js
@@ -4,6 +4,9 @@ export function validarEmail(email) {
+  if (!email || email.trim() === "") {
+    return false;
+  }
   return email.includes("@");
 }
```

**Saída esperada (`git show --name-only 8a2f1b4`):**

```console
commit 8a2f1b4d9c0e3f7a1b2c4d5e6f7a8b9c0d1e2f3a
Author: Carlos Mendes <carlos@exemplo.com>
Date:   Fri Mar 13 10:15:42 2026 -0300

    fix: valida email vazio no formulario de cadastro

src/validacao.js
```

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Combine `git log` + `git show` em auditorias:** rode `git log --oneline` para localizar o hash curto do commit desejado e, em seguida, `git show <hash>` para inspecionar exatamente o que mudou nele.

> [!NOTE]
> **Não precisa do hash inteiro:** os primeiros 7 caracteres do hash (como `8a2f1b4`) costumam ser suficientes para o Git identificar o commit de forma única.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-show` (git-scm.com)](https://git-scm.com/docs/git-show)
- [Como o Git Funciona por Baixo dos Panos](../../conceitos/02-como-o-git-funciona-por-baixo-dos-panos.md)
- [`git log` — Visualização do Histórico de Commits](./01-git-log.md)

---

[⬅️ Anterior: 02. git diff](./02-git-diff.md) | [📚 Índice da Categoria](./README.md) | [Próximo: Ramificação ➡️](../ramificacao/README.md)
