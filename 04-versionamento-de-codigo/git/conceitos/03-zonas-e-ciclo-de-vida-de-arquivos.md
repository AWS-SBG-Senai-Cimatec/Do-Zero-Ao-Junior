# 03. Zonas e Ciclo de Vida de Arquivos

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Conceitos](./README.md)

Para trabalhar com o Git de forma confiável, é indispensável compreender onde os seus arquivos estão localizados e qual é o estado de cada um em determinado momento.

Ao contrário de um sistema de arquivos comum do sistema operacional, o Git divide o ambiente de desenvolvimento em **quatro zonas distintas** e classifica os arquivos em **quatro estados possíveis**. Esse controle garante que nenhuma alteração entre no histórico sem a sua intenção explícita.

---

## 🗺️ As 4 Zonas de Trabalho do Git

O fluxo de dados no Git acontece pela movimentação de arquivos entre quatro áreas fundamentais:

1. **Working Directory (Diretório de Trabalho):** é a pasta física no seu computador onde você cria, edita e apaga os arquivos do projeto. É o seu ambiente ativo de código.
2. **Staging Area / Index (Área de Preparação):** uma zona intermediária (armazenada em `.git/index`) que guarda o rascunho exato do que fará parte do próximo _snapshot_.
3. **Local Repository (Repositório Local):** o banco de dados do Git salvo na sua máquina (pasta `.git`), onde os commits ficam gravados de forma permanente no seu histórico.
4. **Remote Repository (Repositório Remoto):** o repositório hospedado em um servidor na nuvem (como GitHub ou GitLab), usado para compartilhar código e colaborar com a equipe.

---

## 🔄 Os 4 Estados de um Arquivo

Dentro do diretório de trabalho, cada arquivo se enquadra em uma das quatro categorias do seu ciclo de vida:

| Estado             | Nome em Inglês | Descrição                                                                                        |
| :----------------- | :------------- | :----------------------------------------------------------------------------------------------- |
| **Não Rastreado**  | _Untracked_    | Arquivo recém-criado na pasta do projeto que o Git ainda não monitora.                           |
| **Não Modificado** | _Unmodified_   | Arquivo já rastreado pelo Git que não sofreu alterações desde o último commit.                   |
| **Modificado**     | _Modified_     | Arquivo rastreado que teve seu conteúdo alterado, mas cujas mudanças ainda não foram preparadas. |
| **Preparado**      | _Staged_       | Arquivo com alterações registradas na _Staging Area_, pronto para entrar no próximo commit.      |

### Ciclo de Vida dos Estados

```mermaid
flowchart LR
    U["Untracked (Não Rastreado)"] -->|"git add"| S["Staged (Preparado)"]
    S -->|"git commit"| UM["Unmodified (Não Modificado)"]
    UM -->|"Editar arquivo"| M["Modified (Modificado)"]
    M -->|"git add"| S
    M -->|"git restore"| UM
    S -->|"git restore --staged"| M
    UM -->|"git rm"| U
```

> [!IMPORTANT]
> **Um arquivo pode estar simultaneamente `Staged` e `Modified`!**
>
> Imagine que você edita `app.js`, roda `git add app.js` (ele vai para _Staged_) e, **antes de fazer o commit**, edita `app.js` novamente. Nesse momento, a primeira edição está na _Staging Area_ e a segunda está apenas no _Working Directory_. O `git status` exibirá `app.js` nas duas seções — e, se você rodar `git commit` agora, apenas a versão que estava na _Staging Area_ será gravada! Para incluir as edições mais recentes, basta rodar `git add app.js` de novo.

---

## 📊 Fluxo de Comandos Entre as Zonas

O diagrama a seguir ilustra como os arquivos e commits transitam entre as quatro zonas de trabalho ao executar os comandos fundamentais do Git:

```mermaid
sequenceDiagram
    autonumber

    box rgba(190, 190, 190, 0.2) Repositório Local
        participant WD as Working Directory
        participant SA as Staging Area (Index)
        participant LH as Repository (HEAD)
    end

    box rgba(190, 190, 190, 0.2) Repositório Remoto
        participant RH as Repository (HEAD)
    end

    Note over WD,RH: Fluxo de arquivos e commits entre as quatro zonas de trabalho

    WD->>SA: git add
    Note over WD,SA: Arquivos selecionados são adicionados<br/>à área de preparação (staging)

    SA->>LH: git commit
    Note over SA,LH: Arquivos staged são registrados<br/>como um novo commit local

    LH->>RH: git push
    Note over LH,RH: Commits locais são enviados<br/>ao repositório remoto

    RH->>LH: git pull
    Note over RH,LH: Commits remotos são obtidos<br/>e integrados ao repositório local

    LH->>WD: git checkout
    Note over LH,WD: Arquivos da versão selecionada<br/>são restaurados no diretório de trabalho
```

### Entendendo a movimentação dos comandos

- **`git add`**: envia as alterações selecionadas do _Working Directory_ para a _Staging Area_.
- **`git commit`**: registra as alterações da _Staging Area_ de forma permanente no _Local Repository_.
- **`git push`**: envia os commits do _Local Repository_ para atualizar o _Remote Repository_ (ex.: GitHub).
- **`git fetch`**: baixa as novidades do _Remote Repository_ para o seu _Local Repository_ **sem alterar** o seu _Working Directory_ nem mesclar nada automaticamente — ideal para inspecionar o que mudou antes de integrar.
- **`git pull`**: sincroniza e baixa as alterações do _Remote Repository_ diretamente para o repositório local e para o _Working Directory_ (na prática, equivale a um `git fetch` seguido de integração com `merge` ou `rebase`).

> [!TIP]
> **Boa prática:** rode `git status` com frequência — especialmente antes de `git add` ou `git commit`. Ele exibe um **raio-X instantâneo** de em qual zona e estado cada arquivo se encontra!

### Comandos modernos: `git switch` e `git restore` (vs. `git checkout`)

Em tutoriais antigos (e em alguns diagramas clássicos), você verá o comando `git checkout` sendo usado para quase tudo: trocar de branch, recuperar arquivos e até criar branches. A partir do Git 2.23, essa responsabilidade foi dividida em dois comandos mais claros e seguros:

| Comando Moderno                      | O que faz                                                                                                           | Substitui o antigo          |
| :----------------------------------- | :------------------------------------------------------------------------------------------------------------------ | :-------------------------- |
| **`git switch <branch>`**            | Alterna entre branches (ou cria com `-c`).                                                                          | `git checkout <branch>`     |
| **`git restore --staged <arquivo>`** | Remove o arquivo da _Staging Area_ e devolve as alterações para o _Working Directory_, mantendo seu código intacto. | `git reset HEAD <arquivo>`  |
| **`git restore <arquivo>`**          | Descarta alterações não salvas no _Working Directory_, restaurando o arquivo para o estado do último commit.        | `git checkout -- <arquivo>` |

> [!WARNING]
> O comando `git restore <arquivo>` (sem `--staged`) **descarta permanentemente** as alterações locais daquele arquivo que ainda não foram commitadas. Use-o apenas quando tiver certeza de que deseja jogar aquelas edições fora.

---

## ✅ Checklist de Revisão

- [ ] Consigo diferenciar as **4 zonas** (_Working Directory_, _Staging Area_, _Local Repository_ e _Remote Repository_).
- [ ] Sei explicar por que um mesmo arquivo pode aparecer como **Staged** e **Modified** ao mesmo tempo no `git status`.
- [ ] Entendo a diferença entre `git fetch` (baixa sem mesclar) e `git pull` (baixa e integra).
- [ ] Sei quando usar `git restore --staged` vs. `git restore` e por que preferir `git switch`/`git restore` em vez de `git checkout`.

---

## 📚 Referências

- [Pro Git Book (PT-BR) — Gravando Alterações no Repositório](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Gravando-Altera%C3%A7%C3%B5es-em-Seu-Reposit%C3%B3rio)
- [Documentação Oficial — `git restore`](https://git-scm.com/docs/git-restore)
- [Documentação Oficial — `git fetch`](https://git-scm.com/docs/git-fetch)

---

[⬅️ Anterior: 02. Como o Git Funciona por Baixo dos Panos](./02-como-o-git-funciona-por-baixo-dos-panos.md) | [📚 Índice de Conceitos](./README.md) | [Próximo: 04. Configuração, Rastreabilidade e Identidade ➡️](./04-configuracao-rastreabilidade-e-identidade.md)
