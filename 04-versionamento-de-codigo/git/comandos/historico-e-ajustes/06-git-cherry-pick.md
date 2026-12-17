# 06. git cherry-pick — Aplicando Commits Específicos na Branch Atual

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Histórico e Ajustes](./README.md)

## 🎯 O que faz

O `git cherry-pick` copia as alterações de **um ou mais commits específicos** de outra branch e as aplica diretamente na sua branch atual, criando novos commits no topo dela — sem precisar mesclar todo o histórico da branch de origem. É muito usado para aplicar correções urgentes (*hotfixes*) em produção ou reaproveitar um commit pontual.

> 💡 **Analogia — Escolhendo uma Única Página do Relatório:**
> Imagine que um colega escreveu um relatório de vinte páginas, mas você precisa apenas da página 7 para o seu trabalho atual. Em vez de anexar o relatório inteiro, você **destaca somente aquela página** e inclui no seu caderno.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git cherry-pick <commit>` | Aplica as alterações de um único commit na branch atual e cria um novo commit. | Para trazer uma correção pontual de outra branch. |
| `git cherry-pick <c1> <c2>` | Aplica múltiplos commits específicos na ordem informada. | Quando você precisa de 2 ou 3 commits isolados. |
| `git cherry-pick <A>..<B>` | Aplica um intervalo sequencial de commits (depois de `A` até `B`, inclusive). | Quando precisa copiar uma pequena sequência contínua de commits. |
| `git cherry-pick -x <commit>` | Aplica o commit e registra automaticamente `(cherry picked from commit <hash>)` na mensagem. | **Ótima prática em hotfixes**, para manter rastreabilidade da origem do commit. |
| `git cherry-pick --no-commit <commit>` (ou `-n`) | Aplica as alterações diretamente na *staging area* sem criar o commit automaticamente. | Quando você quer revisar, ajustar ou juntar commits antes de commitar. |
| `git cherry-pick --continue` | Conclui o cherry-pick após você resolver conflitos e rodar `git add`. | Quando o cherry-pick pausou por conflito. |
| `git cherry-pick --abort` | Cancela a operação em andamento e restaura o estado anterior. | Quando prefere desistir do cherry-pick após um conflito. |

---

## 💻 Exemplos Práticos e Saída Esperada

Primeiro, consulte o histórico da branch de origem para descobrir os hashes dos commits:

```bash
git log --oneline
```

```console
a1b2c3d Corrige validacao do formulario
e4f5a6b Adiciona tela de cadastro
9c8d7e6 Cria estrutura inicial
```

### 1. Aplicar um único commit com rastreabilidade (`-x`)

```bash
git switch minha-feature
git cherry-pick -x a1b2c3d
```

```console
[minha-feature 5f6a7b8] Corrige validacao do formulario
 Date: Tue Dec 15 14:20:00 2026 -0300
 1 file changed, 3 insertions(+), 1 deletion(-)
```

A mensagem do novo commit `5f6a7b8` incluirá automaticamente a linha `(cherry picked from commit a1b2c3d...)`.

### 2. Aplicar múltiplos commits ou um intervalo (`A..B`)

```bash
# Commits avulsos (aplicados na ordem informada)
git cherry-pick 9c8d7e6 a1b2c3d

# Intervalo sequencial: exclui 9c8d7e6 e inclui todos até a1b2c3d
git cherry-pick 9c8d7e6..a1b2c3d

# Para incluir também o primeiro commit do intervalo, adicione ^
git cherry-pick 9c8d7e6^..a1b2c3d
```

### 3. Aplicar alterações sem commitar imediatamente (`--no-commit`)

```bash
git cherry-pick --no-commit a1b2c3d
```

Assim como no `git revert --no-commit`, o `git cherry-pick --no-commit` já coloca as alterações diretamente na **staging area** (*índice*). Por isso, para inspecionar o diff antes de commitar, use **`git diff --staged`**:

```bash
git status --short
git diff --staged
```

```console
M  src/validacao.js
```

Quando estiver satisfeito, basta registrar o commit (sem precisar rodar `git add`, a menos que edite algo a mais):

```bash
git commit -m "fix(form): aplica correcao de validacao"
```

### 4. Resolvendo conflitos durante o cherry-pick

```bash
# 1. Veja os arquivos afetados
git status

# 2. Resolva os conflitos manualmente no editor e salve

# 3. Marque como resolvido e continue
git add <arquivo>
git cherry-pick --continue
```

Para cancelar tudo e voltar ao estado anterior:

```bash
git cherry-pick --abort
```

---

## 🗺️ Diagrama Visual

```mermaid
flowchart LR
    subgraph ANTES["Antes do git cherry-pick C"]
        direction LR
        A1["A"] --> B1["B"] --> C1["C (main)"]
        B1 --> D1["D"] --> E1["E (minha-feature)"]
    end

    subgraph DEPOIS["Depois do git cherry-pick C em minha-feature"]
        direction LR
        A2["A"] --> B2["B"] --> C2["C (main)"]
        B2 --> D2["D"] --> E2["E"] --> CP["C' (minha-feature)"]
        C2 -. "copiado" .-> CP
    end

    ANTES --> DEPOIS
```

O commit `C'` contém as mesmas alterações de `C`, mas é um **novo commit** com hash próprio na branch `minha-feature`.

---

## ⚖️ `git cherry-pick` ou `git rebase`?

| Critério | `git cherry-pick` | [`git rebase`](./05-git-rebase.md) |
| :--- | :--- | :--- |
| **Escopo** | Seleciona um ou poucos commits específicos de outra branch. | Reaplica toda uma sequência de commits sobre uma nova base. |
| **Caso de uso clássico** | Levar um *hotfix* da `main` para uma branch de release (ou vice-versa). | Atualizar sua feature branch inteira com o estado atual da `main`. |
| **Risco de duplicação** | Pode duplicar commits se a branch de origem for mesclada depois. | Mantém a relação linear sem duplicar commits na mesma branch. |

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> Ao fazer cherry-pick para branches públicas (como `main` ou `release`), use a flag **`-x`** para registrar na mensagem de qual commit original veio a alteração. Isso facilita muito auditorias futuras.

> [!WARNING]
> **Não abuse do `git cherry-pick` como substituto do `merge` ou `rebase`!**
> Como o cherry-pick cria **novos commits com hashes diferentes**, aplicar muitos commits avulsos entre branches que depois serão mescladas pode gerar histórico duplicado e conflitos desnecessários. Reserve-o para casos pontuais (como hotfixes).

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-cherry-pick`](https://git-scm.com/docs/git-cherry-pick)
- [Pro Git — Fundamentos do Git](https://git-scm.com/book/pt-br/v2)
- [Comando relacionado: `git rebase`](./05-git-rebase.md)
- [Guia: Desfazendo erros e salvando seu dia](../../guias/guia-04-desfazendo-erros-e-salvando-seu-dia.md)

---

[⬅️ Anterior: git rebase](./05-git-rebase.md) | [📚 Índice da Categoria](./README.md) | [Próximo: Guias Práticos de Git ➡️](../../guias/README.md)
