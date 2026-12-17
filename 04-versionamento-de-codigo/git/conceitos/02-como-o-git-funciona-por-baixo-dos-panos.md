# 02. Como o Git Funciona por Baixo dos Panos

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Conceitos](./README.md)

Para utilizar o Git com confiança, é fundamental entender o seu **modelo interno**. Enquanto a maioria dos sistemas de controle de versão tradicionais enxerga os arquivos como conjuntos de diferenças ao longo do tempo (*deltas*), o Git opera de forma completamente diferente: ele trabalha com **fotografias instantâneas (*snapshots*)** do projeto.

Compreender como o Git armazena dados de forma segura por meio de hashes e objetos internos desmistifica a ferramenta e elimina o medo de "quebrar o repositório" no dia a dia.

---

## 📸 Snapshots vs. Deltas

A principal diferença entre o Git e sistemas mais antigos (como SVN e CVS) está na forma como os dados são pensados e armazenados:

### Sistemas Tradicionais (Baseados em Deltas)
- Guardam um arquivo inicial e, a cada alteração, registram apenas a lista de modificações de texto (*diffs* ou *deltas*) aplicadas sobre ele.
- **Desvantagem:** para reconstruir o arquivo em um ponto específico da história, o sistema precisa processar sequencialmente todas as diferenças acumuladas desde a versão inicial.

### O Modelo do Git (Baseado em Snapshots)
- A cada *commit*, o Git tira uma **"foto" completa** do estado de todos os arquivos do repositório naquele momento.
- **Vantagem:** para não desperdiçar espaço duplicando dados, se um arquivo não sofreu alterações entre um commit e outro, o Git não o salva novamente — ele cria apenas um **ponteiro (link)** para a cópia idêntica já armazenada anteriormente.

| Característica | Armazenamento por Deltas | Armazenamento por Snapshots (Git) |
| :--- | :--- | :--- |
| **Abordagem** | Guarda alterações de texto acumuladas | Guarda fotografias do estado completo |
| **Arquivos inalterados** | Não entram no delta | Reaproveita ponteiros para a cópia existente |
| **Velocidade de restauração** | Mais lenta (recalcula cadeia de deltas) | Instantânea (acessa o snapshot diretamente) |

---

## 🔐 Criptografia e Integridade: O Papel dos Hashes SHA

Tudo no Git é verificado e identificado por um código hexadecimal único gerado a partir do conteúdo exato do objeto — o **hash SHA**:

- **SHA-1 (padrão do Git):** produz um hash de **40 caracteres hexadecimais** (160 bits), usando apenas `0–9` e `a–f`. É o formato padrão da grande maioria dos repositórios atuais.
- **SHA-256 (opcional):** produz um hash de **64 caracteres hexadecimais** (256 bits), oferecendo maior resistência criptográfica. Pode ser ativado na criação do repositório com `git init --object-format=sha256`.

| Algoritmo | Tamanho do Hash | Bits | Uso no Git |
| :--- | :--- | :---: | :--- |
| **SHA-1** | 40 caracteres hexadecimais | 160 bits | Padrão atual (compatibilidade universal) |
| **SHA-256** | 64 caracteres hexadecimais | 256 bits | Opcional via `git init --object-format=sha256` |

O hash garante duas propriedades essenciais:

1. **Integridade imutável:** é impossível alterar um único caractere de um arquivo ou de uma mensagem de commit sem alterar completamente o seu hash.
2. **Rastreabilidade criptográfica:** o Git detecta imediatamente qualquer corrupção de arquivo no disco ou adulteração no histórico.

> [!TIP]
> **Exemplo de Hash SHA-1:** `8a2f1b4c3d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a`
>
> Na prática diária, você só precisa informar os **7 primeiros caracteres** para identificar um commit (ex.: `8a2f1b4`). Se houver ambiguidade entre dois objetos que começam com os mesmos caracteres, o próprio Git avisa e pede mais dígitos. Em repositórios gigantescos como o Kernel do Linux, costuma-se usar de 10 a 12 caracteres.

---

## 📦 Os 4 Objetos Internos do Git

Por baixo dos panos, o Git é um banco de dados chave-valor armazenado no diretório oculto `.git/objects`. A chave é o hash SHA e o valor é um dos **quatro tipos de objetos**:

### 1. `blob` (*Binary Large Object*)
- Armazena **apenas o conteúdo de um arquivo**, sem guardar nome, caminho ou data de modificação.
- Se dois arquivos em pastas diferentes tiverem exatamente o mesmo conteúdo, o Git armazena apenas **um único `blob`**.

### 2. `tree` (*Árvore / Diretório*)
- Corresponde a uma pasta do projeto.
- Funciona como um índice que lista `blobs` e subpastas (`trees`), associando cada hash ao seu nome de arquivo e permissões.

### 3. `commit` (*Snapshot e Histórico*)
- Representa o estado do projeto em um instante específico.
- Aponta para a `tree` raiz daquele snapshot, guarda autor, committer, data, mensagem explicativa e o hash do(s) **commit(s) pai(s)**, formando a cadeia do histórico.

### 4. `tag` (*Marcador de Versão*)
- Marca um ponto importante da história (geralmente um lançamento, como `v1.0.0`).
- No Git existem **dois tipos de tag**, e apenas um deles cria um objeto interno:
  - **Lightweight tag (tag leve):** é apenas um ponteiro simples (um arquivo em `.git/refs/tags/`) que aponta direto para um commit, como uma branch que nunca se move. Criada com `git tag v1.0.0`.
  - **Annotated tag (tag anotada):** é um **objeto `tag` completo** salvo em `.git/objects`, com hash próprio, nome e e-mail de quem criou, data, mensagem e suporte a assinatura GPG. Criada com `git tag -a v1.0.0 -m "Versão inicial"`.

> [!NOTE]
> Para lançamentos oficiais (*releases*), prefira sempre **tags anotadas** (`git tag -a`), pois elas preservam autoria, data e descrição da versão.

### Representação Visual da Árvore de Objetos

```mermaid
graph TD
    Tag["Tag anotada: v1.0.0"] --> C["Commit: Foto do Projeto"]
    C --> T["Tree: Pasta Raiz"]
    T --> B1["Blob: README.md"]
    T --> T2["Tree: pasta src"]
    T2 --> B2["Blob: index.js"]
```

---

## 🔬 Inspecionando Objetos na Prática com `git cat-file`

Você não precisa acreditar apenas na teoria — o comando `git cat-file` permite espiar diretamente os objetos dentro de `.git/objects`:

- `git cat-file -t <hash>`: mostra o **tipo** do objeto (`commit`, `tree`, `blob` ou `tag`).
- `git cat-file -p <hash>`: imprime o **conteúdo legível** (*pretty-print*) do objeto.

```bash
# 1. Descobrir o tipo do objeto apontado pelo HEAD
git cat-file -t HEAD
```

```text
commit
```

```bash
# 2. Ver o conteúdo interno do commit
git cat-file -p HEAD
```

```text
tree 9f2c1a7d4e8b3c5a6f0d1e2b3a4c5d6e7f8a9b0c
parent a41c9e0d5b8f3c2e7a6d1b0f4e9c8a7d3b2f1e60
author Maria Silva <maria@exemplo.com> 1760448000 -0300
committer Maria Silva <maria@exemplo.com> 1760448000 -0300

feat: adiciona página inicial
```

```bash
# 3. Inspecionar a tree referenciada pelo commit
git cat-file -p 9f2c1a7
```

```text
100644 blob e69de29bb2d1d6434b8b29ae775ad8c2e48c5391    README.md
040000 tree 4b825dc642cb6eb9a060e54bf8d69288fbee4904    src
```

```bash
# 4. Ler o conteúdo bruto de um blob
git cat-file -p e69de29
```

---

## ✅ Checklist de Revisão

- [ ] Sei explicar a diferença entre sistemas baseados em **deltas** e o modelo de **snapshots** do Git.
- [ ] Entendo a diferença entre **SHA-1** (40 caracteres, padrão) e **SHA-256** (64 caracteres, opcional).
- [ ] Consigo descrever o papel dos 4 objetos do Git (`blob`, `tree`, `commit`, `tag`) e diferenciar *lightweight tag* de *annotated tag*.
- [ ] Sei usar `git cat-file -t` e `git cat-file -p` para inspecionar objetos internos.

---

## 📚 Referências

- [Pro Git Book (PT-BR) — O Básico do Git (Snapshots, não Diferenças)](https://git-scm.com/book/pt-br/v2/Come%C3%A7ando-O-B%C3%A1sico-do-Git)
- [Pro Git Book (PT-BR) — Objetos do Git](https://git-scm.com/book/pt-br/v2/Funcionamento-Interno-do-Git-Objetos-do-Git)
- [Documentação Oficial — `git cat-file`](https://git-scm.com/docs/git-cat-file)

---

[⬅️ Anterior: 01. Sistemas de Controle de Versão](./01-sistemas-de-controle-de-versao.md) | [📚 Índice de Conceitos](./README.md) | [Próximo: 03. Zonas e Ciclo de Vida de Arquivos ➡️](./03-zonas-e-ciclo-de-vida-de-arquivos.md)
