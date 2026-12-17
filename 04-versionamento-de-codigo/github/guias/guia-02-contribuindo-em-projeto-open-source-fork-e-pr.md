# Guia 02: Contribuindo em Projetos Open Source com Fork e Pull Request

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Guias Práticos](./README.md)

## 🎯 Cenário, Objetivos e Pré-requisitos

### Cenário

Você encontrou um projeto Open Source interessante no GitHub e percebeu um erro de documentação ou uma pequena melhoria que gostaria de enviar. Como você não faz parte da equipe mantenedora, não tem permissão para fazer `git push` direto no repositório original — e é exatamente para isso que existe o fluxo de **Fork + Pull Request**.

### Objetivos

Ao final deste guia, você será capaz de:

- Diferenciar repositório original, fork, clone, branch, commit e Pull Request.
- Encontrar boas tarefas iniciais (como issues marcadas com `good first issue`).
- Criar um fork, cloná-lo via SSH e configurar o remoto `upstream`.
- Criar uma branch isolada, registrar commits e abrir um Pull Request bem descrito.
- Manter seu fork sincronizado tanto pela interface web (**Sync fork**) quanto pelo terminal.

### Pré-requisitos

- Chave SSH configurada no GitHub ([Guia 01: Configurando uma Chave SSH do Zero](./guia-01-configurando-chave-ssh-do-zero.md)).
- Conhecimento conceitual de [Fork](../conceitos/04-fork.md), [Pull Requests](../conceitos/03-pull-requests.md) e [Remotos (`git remote`)](../../git/comandos/sincronizacao/01-git-remote.md).
- Familiaridade básica com commits e branches.

---

## 🗺️ Visão Geral do Fluxo

Open Source é um modelo de desenvolvimento no qual o código-fonte é aberto para estudo, uso e contribuição conforme sua licença.

| Conceito | O que significa |
| --- | --- |
| **Repositório original** | Projeto mantido pela comunidade ou pelos responsáveis (`upstream`). |
| **Fork** | Cópia do repositório hospedada na sua própria conta do GitHub (`origin`). |
| **Clone** | Cópia local do repositório baixada para o seu computador. |
| **Branch** | Linha de desenvolvimento isolada dentro de um repositório. |
| **Commit** | Registro de um conjunto coeso de alterações no histórico. |
| **Pull Request (PR)** | Proposta formal para revisar e integrar suas alterações no projeto original. |

Pense no **repositório original** como um **livro publicado**. O **fork** é a sua cópia pessoal sobre a qual você tem liberdade para rabiscar e propor melhorias; o **clone** é a cópia que você leva para a sua mesa (computador); e o **Pull Request** é a carta formal sugerindo suas correções para a editora responsável pela publicação.

```mermaid
flowchart TD
    A["Repositório original (upstream)"] --> B["Criar Fork na sua conta (origin)"]
    B --> C["Clonar o Fork para o computador"]
    C --> D["Configurar remoto upstream"]
    D --> E["Criar uma branch de trabalho"]
    E --> F["Editar arquivos e revisar com git diff"]
    F --> G["Commit e git push para origin"]
    G --> H["Abrir Pull Request no repositório original"]
    H --> I["Code Review e possível integração"]
```

> [!NOTE]
> Abrir um Pull Request não garante integração imediata. Os mantenedores podem pedir ajustes, fazer perguntas, aprovar ou fechar a proposta conforme as diretrizes do projeto.

---

## 🛠️ Passo a Passo Prático

### 1. Escolha um repositório e uma contribuição

Antes de alterar qualquer arquivo em um projeto público:

1. Leia o `README.md` e o arquivo `CONTRIBUTING.md` (se existir).
2. Verifique a licença e o código de conduta do projeto.
3. Acesse a aba **Issues** e filtre pela label `good first issue` — ela é usada pela comunidade para sinalizar tarefas acolhedoras e bem delimitadas para quem está contribuindo pela primeira vez.
4. Comece com uma contribuição pequena e útil, como corrigir um erro de digitação, atualizar um exemplo ou melhorar uma explicação.

> [!TIP]
> Antes de investir tempo em uma alteração grande, comente na Issue perguntando se você pode assumir a tarefa. Isso evita trabalho duplicado e alinha expectativas com os mantenedores.

---

### 2. Crie um fork

Na página do repositório original no GitHub:

1. Clique no botão **Fork** (canto superior direito).
2. Escolha sua conta pessoal em **Owner**.
3. Mantenha o nome do repositório (ou ajuste se necessário) e marque **Copy the `main` branch only**.
4. Clique em **Create fork**.

Se o projeto original for `github.com/comunidade/projeto`, seu fork ficará em `github.com/SEU-USUARIO/projeto`.

---

### 3. Clone seu fork para o computador

Na página do **seu fork**, clique em **Code**, selecione a aba **SSH** e copie a URL. No terminal, execute:

```bash
git clone git@github.com:SEU-USUARIO/REPOSITORIO.git
cd REPOSITORIO
git status
```

> [!NOTE]
> Este guia usa URLs **SSH** (configuradas no [Guia 01](./guia-01-configurando-chave-ssh-do-zero.md)). Caso ainda não tenha configurado SSH, você pode usar a URL HTTPS (`https://github.com/SEU-USUARIO/REPOSITORIO.git`) como alternativa.

---

### 4. Configure o repositório original como `upstream`

Ao clonar seu fork, o Git cria automaticamente o remoto `origin` apontando para o seu fork. Agora adicione um segundo remoto chamado `upstream` apontando para o repositório original:

```bash
git remote add upstream git@github.com:PROPRIETARIO-ORIGINAL/REPOSITORIO.git
```

Confira os remotos configurados:

```bash
git remote -v
```

Saída esperada:

```console
origin    git@github.com:SEU-USUARIO/REPOSITORIO.git (fetch)
origin    git@github.com:SEU-USUARIO/REPOSITORIO.git (push)
upstream  git@github.com:PROPRIETARIO-ORIGINAL/REPOSITORIO.git (fetch)
upstream  git@github.com:PROPRIETARIO-ORIGINAL/REPOSITORIO.git (push)
```

- `origin`: seu fork (para onde você faz `push`).
- `upstream`: repositório original (de onde você busca atualizações com `fetch`).

---

### 5. Atualize a `main` e crie uma branch de trabalho

Garanta que sua branch principal está sincronizada com o projeto original antes de criar sua branch:

```bash
git fetch upstream
git switch main
git merge upstream/main
```

Agora crie uma branch específica para a sua contribuição:

```bash
git switch -c docs/corrige-documentacao
```

Use nomes curtos e descritivos, como `docs/corrige-readme`, `fix/corrige-link-quebrado` ou `feat/adiciona-exemplo`.

> [!IMPORTANT]
> Nunca faça alterações diretamente na branch `main` do seu fork. Trabalhar em uma branch separada mantém seu fork limpo para futuras contribuições e facilita a revisão.

---

### 6. Faça as alterações, revise e faça commit

Edite os arquivos no seu editor de código e revise tudo antes de registrar o commit:

```bash
git status
git diff
```

Adicione apenas os arquivos relacionados à sua contribuição, confira o que está no *staging* e crie o commit:

```bash
git add caminho/do/arquivo.md
git diff --staged
git commit -m "docs: corrige exemplo de instalacao no README"
```

---

### 7. Envie sua branch para o fork (`origin`)

```bash
git push -u origin docs/corrige-documentacao
```

A flag `-u` vincula sua branch local à branch remota no seu fork. Se você precisar enviar novos commits depois de receber feedback, bastará executar `git push`.

---

### 8. Abra o Pull Request

1. Acesse a página do seu fork no GitHub.
2. Clique no banner **Compare & pull request** (ou em **Contribute → Open pull request**).
3. Confira com atenção os quatro seletores no topo:
   - **base repository:** `PROPRIETARIO-ORIGINAL/REPOSITORIO` | **base:** `main`
   - **head repository:** `SEU-USUARIO/REPOSITORIO` | **compare:** `docs/corrige-documentacao`
4. Revise a lista de arquivos alterados e o diff.
5. Escreva um título claro e uma descrição objetiva explicando **o quê** mudou e **por quê**.
6. Clique em **Create pull request**.

Exemplo de descrição de PR:

```markdown
## Objetivo
Corrigir o exemplo de instalação apresentado na documentação inicial.

## Alterações
- Atualização do comando de instalação no `README.md`.
- Revisão dos links da seção de primeiros passos.

## Validação
- Comando testado localmente no terminal.
- Links e formatação Markdown conferidos.
```

Se os mantenedores solicitarem ajustes durante o Code Review, basta fazer as edições **na mesma branch local**, criar um novo commit e rodar `git push`. O Pull Request aberto será atualizado automaticamente.

---

### 9. Mantenha seu fork atualizado

Enquanto você contribui, o projeto original continua recebendo commits. Você pode manter seu fork sincronizado de duas formas:

#### Pela interface web (mais rápido)

1. Abra a página principal do seu fork no GitHub.
2. Clique no botão **Sync fork** (logo acima da lista de arquivos).
3. Clique em **Update branch**.
4. No terminal local, puxe a atualização para sua máquina com `git switch main` e `git pull origin main`.

#### Pelo terminal (usando `upstream`)

```bash
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

---

## 🧯 Resolução de Problemas Comuns

| Problema | Causa Provável | Como Resolver |
| --- | --- | --- |
| `remote upstream already exists` | O remoto `upstream` já foi adicionado anteriormente. | Verifique com `git remote -v`. Se a URL estiver errada, corrija com `git remote set-url upstream <URL>`. |
| `Repository not found` | Erro de digitação na URL ou repositório privado sem acesso. | Confira o usuário, o nome do repositório e se a chave SSH está autenticada (`ssh -T git@github.com`). |
| `Permission denied` ao fazer `push` | Tentativa de fazer `push` direto para `upstream` em vez de `origin`. | Confirme que está executando `git push -u origin <sua-branch>` e que `origin` aponta para o seu fork. |
| PR mostra commits que não deveriam estar lá | A branch foi criada a partir de outra branch de trabalho em vez da `main` atualizada. | Crie uma nova branch a partir da `main` sincronizada com `upstream/main` e leve apenas as suas alterações. |
| Surgiram conflitos no Pull Request | A `main` do projeto original alterou as mesmas linhas que você editou. | Siga o passo a passo do [Guia 05: Resolvendo Conflitos de PR no GitHub](./guia-05-resolvendo-conflitos-de-pr-no-github.md). |

---

## ✅ Checklist de Conclusão

- [ ] Li o `README.md` e as orientações de contribuição (`CONTRIBUTING.md`) do projeto.
- [ ] Criei um fork do repositório original na minha conta do GitHub.
- [ ] Clonei o fork usando SSH e configurei o remoto `upstream`.
- [ ] Atualizei minha branch `main` e criei uma branch específica para minha contribuição.
- [ ] Revisei as alterações com `git diff` antes de fazer commit.
- [ ] Enviei minha branch para `origin` com `git push -u origin <branch>`.
- [ ] Conferi base, compare e diff antes de abrir o Pull Request com descrição clara.
- [ ] Sei sincronizar meu fork usando **Sync fork** ou `git fetch upstream`.

---

## 📚 Referências

- [GitHub Docs — Sobre forks](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks)
- [GitHub Docs — Criar um fork de um repositório](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)
- [GitHub Docs — Configurar um repositório remoto para um fork](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/working-with-forks/configuring-a-remote-repository-for-a-fork)
- [GitHub Docs — Criar uma pull request de um fork](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork)
- [GitHub Docs — Sincronizar um fork](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)

---

[⬅️ Anterior: Guia 01 — Configurando Chave SSH](./guia-01-configurando-chave-ssh-do-zero.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 03 — GitHub Flow na Prática ➡️](./guia-03-fluxo-em-equipe-github-flow-na-pratica.md)
