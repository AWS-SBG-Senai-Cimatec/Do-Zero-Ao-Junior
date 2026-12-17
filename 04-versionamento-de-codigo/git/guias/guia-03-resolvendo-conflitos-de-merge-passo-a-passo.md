# Guia 03: Resolvendo Conflitos de Merge Passo a Passo

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Guias Práticos](./README.md)

Se você desenvolve software há algum tempo, já deve ter ouvido histórias assustadoras sobre o famoso **"Merge Conflict"** (Conflito de Mesclagem).

Mas aqui vai um segredo logo de início: **conflitos de merge não são erros nem bugs no Git**. Eles são apenas a forma como o Git pede ajuda:

> *"Ei! Duas branches alteraram a mesma linha do mesmo arquivo de formas diferentes. Eu não sei qual das duas versões faz mais sentido para o negócio, então preciso que você, humano, decida qual manter!"*

Neste guia, você vai perder o medo criando um conflito controlado do zero, entendendo cada marcador e resolvendo tudo com total segurança.

---

## 🎬 Cenário, Objetivos e Pré-requisitos

**Cenário:** Duas pessoas da equipe (ou você em duas tarefas paralelas) alteraram a mesma linha do arquivo `config.txt` em branches diferentes: `feat/servidor-prod` e `feat/servidor-staging`. A primeira já foi integrada na `main`; quando você tenta mesclar a segunda também na `main`, o Git pausa o processo e pede sua decisão.

**Ao final deste guia, você será capaz de:**
- Reproduzir um conflito de merge de forma controlada em laboratório.
- Ler e interpretar os marcadores `<<<<<<<`, `=======` e `>>>>>>>`.
- Resolver conflitos manualmente no editor (e conhecer a ajuda visual do VS Code).
- Finalizar o merge commit com `git add` + `git commit` — ou cancelar tudo com `git merge --abort`.

**Pré-requisitos:**
- Ter concluído os [Guias 01](./guia-01-iniciando-seu-primeiro-repositorio.md) e [02](./guia-02-fluxo-de-trabalho-com-feature-branches.md).
- Leituras recomendadas de apoio:
  - [Estratégias de Integração: Merge vs Rebase](../conceitos/07-estrategias-de-integracao-merge-vs-rebase.md)
  - [Comando `git merge`](../comandos/ramificacao/03-git-merge.md)

---

## 🗺️ Visão Geral do Fluxo

```mermaid
gitGraph
    commit id: "chore: config base"
    branch feat/servidor-staging
    checkout feat/servidor-staging
    commit id: "feat: staging"
    checkout main
    branch feat/servidor-prod
    checkout feat/servidor-prod
    commit id: "feat: prod"
    checkout main
    merge feat/servidor-prod
    merge feat/servidor-staging id: "fix: resolve conflito"
```

---

## 🚀 Passo a Passo Prático

> [!NOTE]
> Os comandos abaixo usam sintaxe compatível com **Git Bash (Windows)**, **Linux** e **macOS**. No Windows PowerShell 5.1, substitua `echo "..." > config.txt` por `Set-Content -Path config.txt -Value "..." -Encoding UTF8`.

### 1. Criando a simulação do conflito do zero

Crie uma pasta dedicada de laboratório, inicialize o repositório e crie duas branches alterando a mesma linha de `config.txt`:

```bash
# 1. Cria a pasta do laboratório e inicializa o repositório na branch main
mkdir lab-git-conflitos
cd lab-git-conflitos
git init -b main

# 2. Cria o arquivo base na branch main
echo "Servidor: localhost" > config.txt
git add config.txt
git commit -m "chore: cria arquivo de configuracao base"

# 3. Cria a branch A e altera o servidor para staging
git switch -c feat/servidor-staging
echo "Servidor: staging.meudominio.com" > config.txt
git add config.txt
git commit -m "feat: altera servidor para ambiente de staging"

# 4. Volta para a main, cria a branch B e altera a mesma linha para producao
git switch main
git switch -c feat/servidor-prod
echo "Servidor: prod.meudominio.com" > config.txt
git add config.txt
git commit -m "feat: altera servidor para ambiente de producao"
```

Agora temos duas branches (`feat/servidor-staging` e `feat/servidor-prod`) modificando a mesma linha de `config.txt`.

---

### 2. Integrando na `main` e disparando o conflito (`git merge`)

Primeiro, voltamos para a `main` e integramos `feat/servidor-prod` (que entrará sem problemas via Fast-Forward). Em seguida, tentamos integrar `feat/servidor-staging` também na `main`:

```bash
# 1. Volta para a main e mescla a primeira branch (sem conflito)
git switch main
git merge feat/servidor-prod

# 2. Tenta mesclar a segunda branch na main (dispara o conflito!)
git merge feat/servidor-staging
```

O Git pausará o merge e exibirá este aviso:

```console
Auto-merging config.txt
CONFLICT (content): Merge conflict in config.txt
Automatic merge failed; fix conflicts and then commit the result.
```

**Mantenha a calma!** Nada foi perdido — o Git apenas pausou a mesclagem aguardando sua decisão. Se rodar `git status`, verá `both modified: config.txt`.

---

### 3. Entendendo os marcadores de conflito

Abra o arquivo `config.txt` no seu editor de código (VS Code, Vim, Nano, etc.). Você verá os marcadores inseridos pelo Git:

```text
<<<<<<< HEAD
Servidor: prod.meudominio.com
=======
Servidor: staging.meudominio.com
>>>>>>> feat/servidor-staging
```

O que cada marcador significa:
- **`<<<<<<< HEAD`**: início do bloco com o conteúdo atual da **branch onde você está** (`main`, que já recebeu `feat/servidor-prod`).
- **`=======`**: linha divisória central entre as duas versões.
- **`>>>>>>> feat/servidor-staging`**: fim do bloco com o conteúdo vindo da **branch que está sendo mesclada**.

> [!TIP]
> **Dica no VS Code:** ao abrir um arquivo com conflito no VS Code, ele destaca os dois blocos em cores diferentes e exibe atalhos clicáveis logo acima do marcador: **Accept Current Change** (mantém `HEAD`), **Accept Incoming Change** (mantém a branch mesclada), **Accept Both Changes** (mantém ambas) e o botão **Resolve in Merge Editor** para comparação lado a lado.

---

### 4. Resolvendo o conflito manualmente

Suponha que a equipe decidiu manter o endereço de produção na `main`, adicionando um comentário explicativo. Edite o arquivo `config.txt`, **remova todos os marcadores** (`<<<<<<<`, `=======`, `>>>>>>>`) e deixe apenas o conteúdo final desejado:

```text
# Servidor configurado para o ambiente principal
Servidor: prod.meudominio.com
```

Salve o arquivo.

---

### 5. Concluindo o Merge Commit (`git add` e `git commit`)

Avise ao Git que o conflito em `config.txt` foi resolvido, confira o estado e finalize o merge commit:

```bash
# 1. Marca o arquivo como resolvido adicionando-o à Staging Area
git add config.txt

# 2. Confirma que não restam arquivos em conflito
git status

# 3. Finaliza o merge commit
git commit -m "fix: resolve conflito de configuracao do servidor na main"
```

Confira o resultado no gráfico do histórico:

```bash
git log --oneline --graph --all
```

Por fim, limpe as branches temporárias já integradas:

```bash
git branch -d feat/servidor-prod feat/servidor-staging
```

> [!WARNING]
> **Botão de emergência:** se durante um merge você ficar em dúvida e quiser cancelar tudo para voltar exatamente ao estado anterior à tentativa de mesclagem, execute:
> ```bash
> git merge --abort
> ```

---

## 🔧 Resolução de Problemas Comuns

| Sintoma | Causa provável | Como resolver |
| :--- | :--- | :--- |
| Código quebrou com erro de sintaxe após o merge | Marcadores `<<<<<<<`, `=======` ou `>>>>>>>` esquecidos no arquivo | Busque por `<<<<<<<` no editor, remova os marcadores restantes, teste e faça um novo commit. |
| `error: Committing is not possible because you have unmerged files` | Faltou rodar `git add <arquivo>` depois de editar o conflito | Rode `git status` para ver quais arquivos estão em `both modified`, resolva-os e execute `git add <arquivo>`. |
| Quero desistir do merge no meio do caminho | Conflito maior que o esperado ou branch errada | Execute `git merge --abort` para voltar ao estado limpo anterior. |

---

## 🧠 Desafio de Fixação

**Cenário:** Você encontra o seguinte trecho em `app.js` durante um merge:

```text
<<<<<<< HEAD
const PORT = 3000;
=======
const PORT = 8080;
>>>>>>> feat/porta-api
```

Se o objetivo for manter a porta configurada pela branch `feat/porta-api` (`8080`), como o arquivo deve ficar após a edição manual?

- [ ] **Opção A:**
  ```text
  <<<<<<< HEAD
  =======
  const PORT = 8080;
  >>>>>>> feat/porta-api
  ```
- [ ] **Opção B:**
  ```javascript
  const PORT = 3000;
  const PORT = 8080;
  ```
- [ ] **Opção C:**
  ```javascript
  const PORT = 8080;
  ```

<details>
<summary>Ver resposta</summary>

**Resposta correta: Opção C!**

Para resolver um conflito corretamente, você deve remover **todos os marcadores** (`<<<<<<<`, `=======`, `>>>>>>>`) e deixar **somente o código válido** que deve permanecer no arquivo.

</details>

---

## ✅ Checklist de Conclusão

- [ ] Criei o laboratório de conflito com `git init -b main` e duas branches divergentes
- [ ] Disparei o conflito ao mesclar na `main` e identifiquei o arquivo com `git status`
- [ ] Li e entendi os marcadores `<<<<<<< HEAD`, `=======` e `>>>>>>>`
- [ ] Escolhi o conteúdo final, removi todos os marcadores e salvei o arquivo
- [ ] Marquei como resolvido com `git add config.txt` e concluí com `git commit`
- [ ] Sei como cancelar um merge em andamento com `git merge --abort`

---

## 🔗 Referências

- [Documentação oficial do Git — `git-merge` (How Conflicts Are Presented)](https://git-scm.com/docs/git-merge#_how_conflicts_are_presented)
- [Pro Git — Basic Merge Conflicts](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging#_basic_merge_conflicts)
- [VS Code Docs — Merge Conflicts](https://code.visualstudio.com/docs/sourcecontrol/overview#_merge-conflicts)

---

[⬅️ Anterior: Guia 02 — Feature Branches](./guia-02-fluxo-de-trabalho-com-feature-branches.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 04 — Desfazendo Erros ➡️](./guia-04-desfazendo-erros-e-salvando-seu-dia.md)
