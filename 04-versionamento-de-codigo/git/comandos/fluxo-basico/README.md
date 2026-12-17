# 🔄 Fluxo Básico — Comandos Fundamentais de Entrada

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › **Fluxo Básico**

> [!NOTE]
> **Analogia Central — O Fotógrafo Profissional:** Imagine que você é um fotógrafo documentando a construção de um edifício. Você não tira apenas uma foto do prédio pronto; você registra cada etapa importante para construir um histórico completo.
>
> Primeiro, você abre o estúdio e prepara o equipamento ([`git init`](./01-git-init.md) ou [`git clone`](./02-git-clone.md)). Conforme trabalha, olha no visor para ver o que mudou ([`git status`](./03-git-status.md)). Quando aprova algumas fotos, separa-as na mesa de seleção ([`git add`](./04-git-add.md)). Por fim, cola essas fotos no álbum oficial com uma legenda descrevendo aquele momento ([`git commit`](./05-git-commit.md)). Esse ciclo de **preparar, selecionar e salvar** é a base do Git.

---

## 🗺️ Ciclo de Vida no Fluxo Básico

```mermaid
flowchart LR
    WD["Working Directory<br/>(Arquivos editados)"] -->|"git add"| SA["Staging Area<br/>(Área de preparação)"]
    SA -->|"git commit"| REPO["Repositório Local<br/>(Histórico .git)"]
    WD -.->|"git status"| WD
    SA -.->|"git status"| SA
```

---

## 📚 Comandos desta Categoria

| # | Comando | O que faz | Papel na Analogia |
| :--- | :--- | :--- | :--- |
| 01 | [`git init`](./01-git-init.md) | Inicializa um novo repositório Git local | Abrir o estúdio do zero |
| 02 | [`git clone`](./02-git-clone.md) | Baixa uma cópia completa de um repositório remoto | Receber uma cópia pronta do estúdio |
| 03 | [`git status`](./03-git-status.md) | Mostra o estado atual dos arquivos e da branch | Olhar no visor da câmera |
| 04 | [`git add`](./04-git-add.md) | Move alterações para a *staging area* | Separar fotos na mesa de seleção |
| 05 | [`git commit`](./05-git-commit.md) | Grava o snapshot no histórico com uma mensagem | Colar as fotos no álbum com legenda |

---

## 🔗 Leituras Relacionadas

- [Zonas e Ciclo de Vida de Arquivos](../../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)
- [Guia 01: Iniciando seu Primeiro Repositório](../../guias/guia-01-iniciando-seu-primeiro-repositorio.md)

---

[⬅️ Voltar para Índice de Comandos](../README.md) | [Começar: 01. git init ➡️](./01-git-init.md)
