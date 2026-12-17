# 01. Repositórios no GitHub

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Conceitos](./README.md)

Um **repositório** (*repository*, ou simplesmente *repo*) é o espaço onde ficam armazenados os arquivos de um projeto e todo o histórico de alterações feitas nele. Enquanto o **Git** registra essa linha do tempo localmente no seu computador, o **GitHub** hospeda o repositório na nuvem e acrescenta recursos de colaboração, controle de acesso, documentação e automação.

---

## 1. Repositório Local vs. Repositório Remoto

No fluxo diário de desenvolvimento, você quase sempre trabalha com duas cópias conectadas do mesmo repositório:

- **Repositório local:** vive na pasta do seu computador (onde existe o diretório oculto `.git/`). É nele que você edita código, cria branches e faz commits.
- **Repositório remoto:** vive nos servidores do GitHub. Ele atua como a fonte central de verdade da equipe, permitindo backup em nuvem, revisão de código e colaboração simultânea.

```mermaid
flowchart LR
    L["Repositório Local<br/>(Seu Computador)"] -- "git push" --> R["Repositório Remoto<br/>(GitHub na Nuvem)"]
    R -- "git clone / git pull" --> L
```

> [!TIP]
> Você pode começar um projeto de duas formas: criando o repositório primeiro no GitHub e trazendo-o para sua máquina com `git clone`, ou iniciando localmente com `git init` e conectando-o depois ao remoto com `git remote add origin <url>`.

---

## 2. Visibilidade: Público vs. Privado

Ao criar um repositório, você escolhe quem poderá enxergar e interagir com ele:

| Característica | Repositório Público | Repositório Privado |
| :--- | :--- | :--- |
| **Quem pode visualizar** | Qualquer pessoa na internet | Apenas o dono e colaboradores/equipes autorizados |
| **Quem pode enviar código** | Apenas quem tem permissão (ou via Fork + Pull Request) | Apenas pessoas explicitamente autorizadas |
| **Casos de uso comuns** | Portfólio, projetos Open Source, estudos, bibliotecas abertas | Projetos corporativos, código proprietário, provas técnicas privadas |
| **Custo no GitHub** | Gratuito | Gratuito (com limites em alguns recursos avançados de CI/Pages/proteção) |

> [!WARNING]
> **Nunca envie credenciais ao repositório** — seja ele público ou privado. Senhas, chaves de API, tokens de acesso e arquivos `.env` ficam gravados no histórico do Git mesmo que você apague o arquivo em um commit posterior.

---

## 3. Licenças de Software

Deixar um repositório público **não** significa que outras pessoas têm permissão automática para copiar ou reutilizar o código. Sem uma licença, o código continua protegido por direitos autorais padrão (*All Rights Reserved*): outras pessoas podem visualizá-lo, mas não têm autorização legal para reutilizá-lo ou redistribuí-lo.

> [!IMPORTANT]
> **Risco jurídico para empresas:** Reutilizar código sem licença explícita — mesmo em repositórios públicos — configura violação de direitos autorais. No ambiente corporativo, essa prática expõe a empresa a processos judiciais, sanções financeiras, falhas em auditorias de *compliance* e à necessidade de reescrever ou remover trechos críticos de produtos comerciais.

Principais licenças usadas no mercado:

| Licença | Tipo | O que permite | Principal exigência |
| :--- | :--- | :--- | :--- |
| **MIT** | Permissiva | Usar, copiar, modificar, distribuir e usar comercialmente | Manter o aviso de direitos autorais e o texto da licença |
| **Apache 2.0** | Permissiva | Mesmas liberdades da MIT, com concessão explícita de patentes | Manter avisos de licença/copyright e documentar alterações relevantes |
| **GPLv3** | *Copyleft* forte | Usar, modificar e distribuir livremente | Projetos derivados distribuídos também precisam adotar a licença GPLv3 (código aberto) |

> [!NOTE]
> Em projetos pessoais ou de estudo, a **MIT** costuma ser a escolha mais simples e adotada pela comunidade. Em projetos profissionais, siga sempre a política jurídica da sua empresa ou organização.

---

## 4. Arquivos Especiais de um Repositório

Alguns arquivos na raiz do repositório têm papel especial e são reconhecidos automaticamente pelo GitHub e por quem visita o projeto:

| Arquivo | Função |
| :--- | :--- |
| `README.md` | **Cartão de visitas do projeto.** Renderizado automaticamente na página inicial do repositório. Explica o que o projeto faz, como instalar, executar e testar. |
| `LICENSE` | Define formalmente os termos legais de uso, modificação e distribuição do código. |
| `.gitignore` | Lista arquivos e pastas que o Git deve ignorar (como `node_modules/`, `.env`, caches e arquivos temporários do sistema operacional). |
| `CONTRIBUTING.md` | Guia com regras para quem deseja colaborar: padrão de commits, como abrir Issues, rodar testes locais e enviar Pull Requests. |

### O que não pode faltar em um bom `README.md`

- Nome e breve descrição do projeto;
- Objetivo e principais funcionalidades;
- Pré-requisitos e dependências;
- Passo a passo de instalação e execução;
- Exemplo prático de uso (com comandos ou capturas de tela);
- Como contribuir e qual licença o projeto adota.

---

## 5. Tags, Releases e Topics

À medida que um repositório cresce, o GitHub oferece recursos úteis para organizá-lo e torná-lo fácil de encontrar:

- **Tags:** marcadores fixos que apontam para um commit específico no histórico — muito usados para identificar versões (como `v1.0.0`, `v1.2.0`), geralmente seguindo o *Versionamento Semântico* (`MAJOR.MINOR.PATCH`).
- **Releases:** publicações oficiais construídas a partir de uma Tag. Além de marcar a versão, uma Release permite anexar notas de lançamento (*changelog* com novidades e correções) e arquivos compilados (binários, instaladores, pacotes `.zip`).
- **Topics:** palavras-chave (etiquetas) adicionadas na barra lateral do repositório (ex.: `python`, `react`, `aws`, `api-rest`) que ajudam outras pessoas e recrutadores a descobrirem o projeto pela busca do GitHub.

---

## ✅ Checklist de Revisão

Antes de considerar seu repositório pronto para ser compartilhado, confira:

- [ ] Escolhi a visibilidade adequada (público ou privado) para o objetivo do projeto.
- [ ] Configurei um `.gitignore` e verifiquei se não há senhas, tokens ou arquivos `.env` versionados.
- [ ] Adicionei uma licença (`LICENSE`) compatível com o uso pretendido.
- [ ] Escrevi um `README.md` claro com instruções de instalação e uso.
- [ ] Adicionei *Topics* relevantes na descrição do repositório para facilitar a descoberta.

---

## 📚 Referências

- [GitHub Docs: Sobre repositórios](https://docs.github.com/pt/repositories/creating-and-managing-repositories/about-repositories)
- [GitHub Docs: Licenciando um repositório](https://docs.github.com/pt/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- [GitHub Docs: Sobre READMEs](https://docs.github.com/pt/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [GitHub Docs: Sobre releases](https://docs.github.com/pt/repositories/releasing-projects-on-github/about-releases)
- [Choose a License](https://choosealicense.com/)

---

[⬅️ Anterior: Índice de Conceitos](./README.md) | [📚 Índice](./README.md) | [Próximo: 02. GitHub Issues ➡️](02-issues.md)
