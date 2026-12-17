# 01. Sistemas de Controle de Versão

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Conceitos](./README.md)

Um **Sistema de Controle de Versão** (**VCS** — *Version Control System*) é uma ferramenta responsável por gerenciar e registrar todas as alterações feitas em arquivos e códigos-fonte ao longo do tempo. Ele funciona como uma **"máquina do tempo"** para o projeto, permitindo recuperar versões antigas, acompanhar quem fez cada modificação e integrar o trabalho de múltiplos desenvolvedores de forma organizada.

Sem um VCS, o desenvolvimento de software torna-se caótico e suscetível a perdas graves de dados.

---

## 🛑 O Problema do Versionamento Manual

Antes dos sistemas automatizados, o controle de arquivos era feito manualmente por meio de cópias locais e pastas zipadas. Essa abordagem traz sérios riscos para projetos de qualquer porte:

- **Poluição e confusão:** pastas com nomes como `projeto_v1`, `projeto_final`, `projeto_final_v2` e `projeto_agora_vai_final`.
- **Perda de código:** sobrescrita acidental de alterações quando duas pessoas editam o mesmo arquivo simultaneamente.
- **Falta de rastreabilidade:** impossibilidade de saber *quem* alterou determinada linha, *quando* a alteração foi feita e *por qual motivo*.
- **Recuperação complexa:** dificuldade em reverter um bug específico sem desfazer outras funcionalidades criadas no mesmo período.

---

## 📜 Evolução Histórica dos VCS

Os sistemas de controle de versão evoluíram em três gerações principais:

### 1. Sistemas Locais (ex.: RCS)
- **Como funcionavam:** mantinham um banco de dados simples no próprio computador do usuário para registrar as diferenças (*patches*) dos arquivos.
- **Limitação:** funcionam apenas localmente e não permitem colaboração remota em equipe.

### 2. Sistemas Centralizados (ex.: SVN, CVS)
- **Como funcionavam:** utilizam um único servidor central que armazena todo o histórico do projeto. Os desenvolvedores baixam os arquivos (*checkout*), fazem alterações e enviam de volta (*commit*).
- **Limitação:** ponto único de falha (*Single Point of Failure*). Se o servidor central ficar offline ou o disco corromper, ninguém consegue trabalhar nem consultar o histórico.

### 3. Sistemas Distribuídos (ex.: Git, Mercurial)
- **Como funcionavam:** cada desenvolvedor possui uma cópia completa do repositório em sua máquina local, incluindo todo o histórico de alterações e ramificações (*branches*).
- **Vantagem:** total independência do servidor central para o trabalho diário.

### Comparação Visual: Centralizado vs. Distribuído

```mermaid
flowchart TB
    subgraph Centralizado["VCS Centralizado (SVN / CVS)"]
        SC["Servidor Central (Histórico Completo)"]
        C1["Dev A (Apenas arquivos atuais)"] <--> SC
        C2["Dev B (Apenas arquivos atuais)"] <--> SC
    end

    subgraph Distribuido["VCS Distribuído (Git)"]
        SR["Servidor Remoto (Histórico Completo)"]
        D1["Dev A (Repositório + Histórico Completo)"] <--> SR
        D2["Dev B (Repositório + Histórico Completo)"] <--> SR
    end
```

### Tabela Comparativa dos Modelos

| Modelo | Armazenamento do Histórico | Dependência da Rede | Ponto Único de Falha |
| :--- | :--- | :--- | :--- |
| **Local** | Apenas na máquina local | 🟢 Nenhuma | 🟡 Alto (falha no disco local) |
| **Centralizado** | Apenas no servidor central | 🔴 Alta (exige conexão constante) | 🔴 Altíssimo (falha no servidor) |
| **Distribuído (Git)** | Servidor e todas as máquinas | 🟡 Baixa (apenas no `push`/`pull`/`fetch`) | 🟢 Nulo (múltiplas cópias completas) |

---

## ⚡ Benefícios Essenciais do Modelo Distribuído

O Git adota o modelo distribuído e oferece vantagens cruciais para a engenharia de software moderna:

1. **Trabalho offline:** commits, consultas de histórico, criação e fusão de *branches* são executados localmente, sem necessidade de conexão com a internet.
2. **Integridade de dados:** cada alteração é identificada por uma chave criptográfica única (hash SHA), garantindo que o código não seja alterado ou corrompido sem detecção.
3. **Agilidade e desempenho:** a maioria das operações lê e escreve diretamente no disco local, tornando o processo extremamente rápido.
4. **Histórico completo local:** todo o histórico de commits do projeto está disponível instantaneamente para inspeção na sua máquina.

---

## 🤔 Git vs. GitHub: Qual é a Diferença?

Uma dúvida muito comum no início da carreira é achar que **Git** e **GitHub** são a mesma coisa. Eles trabalham juntos, mas têm papéis totalmente diferentes:

| Critério | Git | GitHub |
| :--- | :--- | :--- |
| **O que é** | Ferramenta de linha de comando (software VCS distribuído) | Plataforma web de hospedagem de repositórios Git e colaboração |
| **Onde roda** | Localmente no seu computador | Na nuvem (servidores da Microsoft/GitHub) |
| **Precisa de internet?** | Não, para o trabalho diário (commits, branches, histórico) | Sim, para sincronizar código e usar recursos colaborativos |
| **Recursos extras** | Controle de versão puro | Pull Requests, Issues, Code Review, GitHub Actions, Pages, Projects |
| **Alternativas** | Mercurial, SVN | GitLab, Bitbucket, Azure Repos, Codeberg |

> [!IMPORTANT]
> Você pode usar o **Git** perfeitamente sem o **GitHub** (por exemplo, versionando um projeto apenas na sua máquina ou usando GitLab/Bitbucket). O contrário, porém, não existe: o **GitHub** foi construído em torno do **Git**.

---

## ✅ Checklist de Revisão

- [ ] Sei explicar por que versionar projetos copiando pastas (`projeto_final_v2`) é um risco em equipe.
- [ ] Entendo a diferença arquitetural entre VCS **centralizado** e **distribuído** (e o conceito de ponto único de falha).
- [ ] Consigo explicar claramente a diferença entre **Git** (ferramenta local) e **GitHub** (plataforma na nuvem).

---

## 📚 Referências

- [Pro Git Book (PT-BR) — Sobre Controle de Versão](https://git-scm.com/book/pt-br/v2/Come%C3%A7ando-Sobre-Controle-de-Vers%C3%A3o)
- [Documentação Oficial do Git](https://git-scm.com/doc)

---

[⬅️ Anterior: Índice de Conceitos](./README.md) | [📚 Índice de Conceitos](./README.md) | [Próximo: 02. Como o Git Funciona por Baixo dos Panos ➡️](./02-como-o-git-funciona-por-baixo-dos-panos.md)
