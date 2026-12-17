# 01. git restore — Restaurando Arquivos e Desfazendo Alterações Locais

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Histórico e Ajustes](./README.md)

## 🎯 O que faz

O `git restore` restaura arquivos no diretório de trabalho (*working tree*) ou remove arquivos da área de preparação (*staging area*), sem criar nem apagar commits no histórico. É a ferramenta moderna e mais clara do Git para desfazer modificações que ainda não foram commitadas ou resgatar a versão de um arquivo que existia em um commit anterior.

> 💡 **Analogia — Voltando ao Parágrafo Anterior:**
> Imagine que você está escrevendo um texto, altera um parágrafo inteiro e percebe que a versão anterior estava muito melhor. O `git restore` permite recuperar aquela versão guardada — seja da **bandeja de preparação** (*staging area*) ou de uma versão já registrada no **repositório**.

Para entender o `git restore`, lembre-se das **três áreas do Git**:
- **Diretório de trabalho (*working tree*):** onde você edita os arquivos no dia a dia.
- **Índice (*staging area*):** a bandeja de preparação onde você coloca o que quer incluir no próximo commit (`git add`).
- **Repositório:** onde ficam registrados os commits e todo o histórico do projeto.

---

## 🛠️ Sintaxe e Flags Essenciais

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git restore <arquivo>` | Restaura o arquivo no diretório de trabalho a partir do índice (*staging*), descartando edições locais. | Quando você editou um arquivo por engano e quer voltar ao último estado salvo no índice/HEAD. |
| `git restore .` | Descarta alterações locais não preparadas de **todos** os arquivos rastreados no diretório atual. | Quando você fez testes exploratórios em vários arquivos e quer limpar tudo de uma vez. |
| `git restore --staged <arquivo>` (ou `-S`) | Retira o arquivo do *staging* mantendo as modificações intactas no diretório de trabalho. | Quando rodou `git add` cedo demais e quer revisar o arquivo antes do commit. |
| `git restore -SW <arquivo>` (ou `--staged --worktree`) | Restaura o arquivo **tanto no staging quanto no diretório de trabalho** de acordo com o `HEAD`. | Quando você já deu `git add` mas decidiu descartar completamente as alterações daquele arquivo. |
| `git restore -p <arquivo>` (ou `--patch`) | Abre um modo interativo para escolher **bloco por bloco** quais trechos descartar. | Quando você quer desfazer apenas algumas linhas de debug e manter o resto do código. |
| `git restore --source=<commit> -- <arquivo>` | Traz o conteúdo do arquivo exatamente como ele estava em um commit específico. | Quando precisa resgatar uma versão antiga de um único arquivo sem mudar de branch. |

---

## 💻 Exemplos Práticos e Saída Esperada

### 1. Descartar alterações locais em um arquivo ou em tudo

```bash
git status --short
git restore arquivo.txt
git status --short
```

```console
 M arquivo.txt
(Sem saída após o restore — o arquivo voltou ao estado original)
```

Para descartar alterações locais em todos os arquivos modificados da pasta atual:

```bash
git restore .
```

### 2. Retirar um arquivo do staging sem perder o código (`--staged`)

Você rodou `git add arquivo.txt`, mas decidiu revisar antes de commitar:

```bash
git restore --staged arquivo.txt
git status --short
```

```console
 M arquivo.txt
```

Note que o `M` mudou da primeira coluna (staging) para a segunda coluna (diretório de trabalho): seu código continua preservado no editor.

### 3. Descartar do staging e do diretório de trabalho juntos (`-SW`)

```bash
git restore -SW arquivo.txt
```

Esse atalho equivale a `--staged --worktree` e restaura as duas áreas para o estado do último commit (`HEAD`).

### 4. Descartar trechos específicos interativamente (`-p`)

```bash
git restore -p src/app.js
```

```console
@@ -10,4 +10,5 @@ function iniciar() {
   carregarConfig();
+  console.log("debug temporario");
   conectarBanco();
 }
(1/1) Discard this hunk from worktree [y,n,q,a,d,e,p,?]? y
```

Digite `y` para descartar o trecho ou `n` para mantê-lo.

### 5. Recuperar um arquivo de um commit anterior (`--source`)

```bash
git restore --source=a1b2c3d -- arquivo.txt
```

O conteúdo de `arquivo.txt` naquele commit é copiado para o seu diretório de trabalho. Nenhum commit novo é criado automaticamente — você decide depois se quer commitar.

---

## 🔑 O que é o hash de um commit?

O **hash** é o código de identificação único gerado pelo Git para cada commit. Ele é formado estritamente por **caracteres hexadecimais**: dígitos de `0` a `9` e letras de `a` a `f`.

Para descobrir o hash resumido dos commits do seu repositório, execute:

```bash
git log --oneline
```

```console
a1b2c3d Corrige validacao do formulario
e4f5a6b Adiciona tela de cadastro
9c8d7e6 Cria estrutura inicial
```

Basta copiar o hash (como `e4f5a6b`) e usá-lo na opção `--source=e4f5a6b`.

---

## 🗺️ Diagrama Visual

```mermaid
flowchart LR
    REPO["Repositório (HEAD / Commit a1b2c3d)"]
    STAGE["Índice (Staging Area)"]
    WT["Diretório de Trabalho (Working Tree)"]

    REPO -- "git restore --staged (tira do staging, mantém edição)" --> STAGE
    STAGE -- "git restore arquivo.txt (descarta edição local)" --> WT
    REPO -- "git restore --source=a1b2c3d -- arquivo.txt" --> WT
```

---

## 🛡️ Boas Práticas e Cuidados

> [!WARNING]
> **Alterações descartadas no diretório de trabalho não podem ser recuperadas pelo Git!**
> Quando você executa `git restore <arquivo>`, `git restore .` ou `git restore -SW <arquivo>`, as edições que nunca foram commitadas são **apagadas permanentemente**. Se houver qualquer dúvida, confira com `git diff` ou guarde antes com [`git stash`](./04-git-stash.md).

> [!NOTE]
> O `git restore` não remove arquivos **não rastreados** (*untracked*, ou seja, arquivos novos que nunca receberam `git add`). Ele atua apenas em arquivos que o Git já conhece.

> [!TIP]
> Em versões antigas de tutoriais você pode ver `git checkout -- <arquivo>` ou `git reset HEAD <arquivo>`. Desde o Git 2.23, o `git restore` substitui ambos com uma sintaxe muito mais clara e menos propensa a erros.

---

## 📖 Referências e Leituras Relacionadas

- [Documentação oficial do Git — `git-restore`](https://git-scm.com/docs/git-restore)
- [Pro Git — Desfazendo Coisas](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Desfazendo-Coisas)
- [Conceito: Zonas e ciclo de vida de arquivos](../../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)
- [Guia: Desfazendo erros e salvando seu dia](../../guias/guia-04-desfazendo-erros-e-salvando-seu-dia.md)

---

[⬅️ Anterior: git push](../sincronizacao/04-git-push.md) | [📚 Índice da Categoria](./README.md) | [Próximo: git reset ➡️](./02-git-reset.md)
