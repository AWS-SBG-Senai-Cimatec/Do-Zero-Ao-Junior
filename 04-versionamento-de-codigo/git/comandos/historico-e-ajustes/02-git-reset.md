# 02. git reset — Movendo a Referência da Branch no Histórico

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Histórico e Ajustes](./README.md)

## 🎯 O que faz

O `git reset` move o ponteiro da sua branch atual (`HEAD`) para outro commit do histórico. Dependendo da flag escolhida (`--soft`, `--mixed` ou `--hard`), ele também decide o que fazer com a área de preparação (*staging area*) e com os arquivos do seu diretório de trabalho (*working tree*).

> 💡 **Analogia — Voltando Páginas no Caderno:**
> Imagine que o histórico do Git é um caderno onde cada commit é uma página registrada. O `git reset` volta o marcador da página atual para uma etapa anterior. Mas voltar o marcador não significa necessariamente rasgar o que você escreveu: você escolhe se quer manter o texto pronto para reenviar (`--soft`), deixá-lo solto como rascunho (`--mixed`) ou apagar tudo e voltar exatamente àquela página (`--hard`).

---

## 🛠️ Sintaxe e Flags Essenciais

```bash
git reset [--soft | --mixed | --hard] <commit>
```

| Opção / Flag | Move o `HEAD`? | Atualiza o *Staging*? | Atualiza o *Working Tree*? | Quando usar |
| :--- | :--- | :--- | :--- | :--- |
| `--soft` | Sim | Não (mantém pronto) | Não (mantém arquivos) | Para refazer ou juntar commits locais sem perder nada do que já estava em staging. |
| `--mixed` *(padrão)* | Sim | Sim (tira do staging) | Não (mantém arquivos) | Para desfazer o commit e revisar/separar as alterações antes de commitar novamente. |
| `--hard` | Sim | Sim (limpa staging) | Sim (descarta edições) | Para descartar commits e alterações locais por completo e voltar exatamente ao commit alvo. |

> [!NOTE]
> O argumento `<commit>` pode ser uma referência relativa — como `HEAD~1` (1 commit atrás) ou `HEAD~3` (3 commits atrás) — ou o hash hexadecimal de um commit específico (ex.: `e4f5a6b`).

---

## 💻 Exemplos Práticos e Saída Esperada

Antes de mover a branch, consulte o histórico resumido para identificar o ponto desejado:

```bash
git log --oneline
```

```console
a1b2c3d Corrige validacao do formulario
e4f5a6b Adiciona tela de cadastro
9c8d7e6 Cria estrutura inicial
```

### 1. Voltar um commit mantendo as alterações no staging (`--soft`)

Ideal quando você commitou cedo demais ou quer apenas reescrever o commit incluindo mais arquivos:

```bash
git reset --soft HEAD~1
git status --short
```

```console
M  src/validacao.js
```

### 2. Voltar um commit mantendo as alterações nos arquivos (`--mixed`, padrão)

Retira as alterações do staging, mas preserva todo o código editado no seu diretório de trabalho:

```bash
git reset HEAD~1
git status --short
```

```console
 M src/validacao.js
```

Agora você pode revisar com `git diff` e selecionar apenas o que deseja com `git add <arquivo>`.

### 3. Voltar um commit descartando tudo (`--hard`)

Restaura o histórico, o índice e os arquivos locais exatamente para o estado de `e4f5a6b`:

```bash
git reset --hard e4f5a6b
```

```console
HEAD is now at e4f5a6b Adiciona tela de cadastro
```

---

## 🗺️ Diagrama Visual

```mermaid
flowchart TD
    RESET["git reset HEAD~1"] --> SOFT["--soft"]
    RESET --> MIXED["--mixed (padrão)"]
    RESET --> HARD["--hard"]

    SOFT --> S1["Move HEAD para trás"]
    S1 --> S2["Mantém Staging intacto"]
    S2 --> S3["Mantém Arquivos intactos"]

    MIXED --> M1["Move HEAD para trás"]
    M1 --> M2["Limpa Staging"]
    M2 --> M3["Mantém Arquivos intactos"]

    HARD --> H1["Move HEAD para trás"]
    H1 --> H2["Limpa Staging"]
    H2 --> H3["Descarta alterações nos Arquivos"]
```

---

## 🛟 Resgatando Commits após um `--hard` Acidental (`git reflog`)

Deu `git reset --hard` por engano e acha que perdeu seus commits para sempre? Calma! O Git mantém um diário local de todos os movimentos do `HEAD` chamado **`reflog`** (por padrão por pelo menos 30 dias).

```bash
# 1. Liste o histórico de movimentos do HEAD
git reflog
```

```console
e4f5a6b HEAD@{0}: reset: moving to e4f5a6b
a1b2c3d HEAD@{1}: commit: Corrige validacao do formulario
e4f5a6b HEAD@{2}: commit: Adiciona tela de cadastro
```

```bash
# 2. Volte para o hash que existia antes do reset acidental
git reset --hard a1b2c3d
```

```console
HEAD is now at a1b2c3d Corrige validacao do formulario
```

> [!NOTE]
> O `git reflog` consegue recuperar **commits** que haviam sido registrados antes do `reset --hard`, mas **não** recupera alterações locais que nunca chegaram a ser commitadas.

---

## 🛡️ Boas Práticas e Cuidados

> [!CAUTION]
> **Evite usar `git reset` em commits já enviados para uma branch compartilhada!**
> Como o `reset` reescreve o histórico, outros colegas que já baixaram aqueles commits terão conflitos sérios ao sincronizar. Se o commit já está público no remoto, prefira [`git revert`](./03-git-revert.md), que desfaz as alterações com segurança criando um novo commit.

> [!WARNING]
> Antes de rodar `git reset --hard`, sempre execute `git status` para garantir que não há alterações locais importantes ainda não commitadas.

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-reset`](https://git-scm.com/docs/git-reset)
- [Pro Git — Desfazendo Coisas](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Desfazendo-Coisas)
- [Comando relacionado: `git revert`](./03-git-revert.md)
- [Guia: Desfazendo erros e salvando seu dia](../../guias/guia-04-desfazendo-erros-e-salvando-seu-dia.md)

---

[⬅️ Anterior: git restore](./01-git-restore.md) | [📚 Índice da Categoria](./README.md) | [Próximo: git revert ➡️](./03-git-revert.md)
