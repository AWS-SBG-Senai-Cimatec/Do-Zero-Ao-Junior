# Guia 02: Fluxo de Trabalho com Feature Branches e Commits Atômicos

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Guias Práticos](./README.md)

Agora que você já sabe inicializar um repositório, é hora de adotar um hábito essencial tanto no trabalho em equipe quanto em projetos solo: **isolar o desenvolvimento de novas funcionalidades em branches separadas**.

Imagine que a branch `main` é a **linha de produção de uma fábrica** rodando perfeitamente. Você nunca testaria uma peça experimental diretamente na esteira principal correndo o risco de parar toda a fábrica, certo? Em vez disso, você monta uma **mesa de testes ao lado** (a sua *feature branch*), constrói e valida tudo com tranquilidade e, quando estiver pronto, integra o resultado à esteira principal.

---

## 🎬 Cenário, Objetivos e Pré-requisitos

**Cenário:** Você recebeu a tarefa de criar uma página de perfil de usuário. Para manter a branch `main` sempre estável, você criará a branch `feat/perfil-usuario`, registrará o desenvolvimento em pequenos passos lógicos (*commits atômicos*), mesclará o resultado de volta na `main` e removerá a branch temporária.

**Ao final deste guia, você será capaz de:**
- Criar e alternar entre branches usando o comando moderno `git switch`.
- Nomear branches seguindo convenções de mercado (`feat/`, `fix/`, `docs/`).
- Dividir uma entrega em commits pequenos, coesos e atômicos.
- Integrar sua branch de volta à `main` com `git merge` e fazer a limpeza com `git branch -d`.

**Pré-requisitos:**
- Ter concluído o [Guia 01](./guia-01-iniciando-seu-primeiro-repositorio.md) (ou criar um repositório de teste rápido no passo inicial).
- Leituras recomendadas de apoio:
  - [Branches e Ponteiros `HEAD`](../conceitos/06-branches-e-ponteiros-head.md)
  - [Anatomia de um Commit e Conventional Commits](../conceitos/05-anatomia-de-um-commit-e-conventional-commits.md)
  - [Comandos de Ramificação (`branch`, `switch`, `merge`)](../comandos/ramificacao/README.md)

---

## 🗺️ Visão Geral do Fluxo

```mermaid
gitGraph
    commit id: "chore: init"
    branch feat/perfil-usuario
    checkout feat/perfil-usuario
    commit id: "feat: html perfil"
    commit id: "style: css perfil"
    checkout main
    merge feat/perfil-usuario
```

---

## 🚀 Passo a Passo Prático

> [!NOTE]
> Se você já está dentro do repositório criado no **Guia 01**, siga direto para o **Passo 1**. Caso esteja começando do zero agora, execute primeiro este setup rápido (Git Bash, Linux ou macOS):
>
> ```bash
> mkdir lab-feature-branch && cd lab-feature-branch
> git init -b main
> echo "# Projeto Perfil" > README.md
> git add README.md
> git commit -m "chore: inicializa repositorio"
> ```

### 1. Garantindo que a base (`main`) está atualizada

Antes de criar qualquer branch nova, certifique-se de estar na branch principal:

```bash
git switch main
```

Se o seu repositório já estiver conectado a um servidor remoto (como o GitHub), atualize a `main` antes de ramificar:

```bash
# Execute apenas se o repositório já tiver um remoto configurado (ex.: origin)
git pull origin main
```

> [!TIP]
> **Por que isso importa?** Em projetos com repositório remoto, criar uma branch a partir de uma `main` desatualizada aumenta bastante a chance de enfrentar conflitos de merge depois. Se o seu repositório for apenas local (como no nosso laboratório), pule o `git pull` e siga para o Passo 2.

---

### 2. Criando e entrando na Feature Branch (`git switch -c`)

Use `git switch -c` (`-c` de *create*) para criar a nova branch e já entrar nela em um único comando:

```bash
git switch -c feat/perfil-usuario
```

**Convenções comuns de prefixos de branch:**
- `feat/nome-da-feature` — novas funcionalidades.
- `fix/nome-do-bug` — correções de erros.
- `docs/nome-da-doc` — alterações apenas em documentação.

Confirme em qual branch você está:

```bash
git branch
```

Saída esperada (o asterisco `*` indica a branch ativa):

```console
* feat/perfil-usuario
  main
```

---

### 3. Fazendo commits incrementais e atômicos

Um **commit atômico** resolve **uma única tarefa lógica**. Em vez de acumular 50 arquivos alterados em um único commit genérico (`"atualizacoes"`), dividimos o trabalho em blocos claros e fáceis de revisar.

Vamos construir a página de perfil em duas etapas:

#### Etapa A: Criando a estrutura HTML

Crie o arquivo `perfil.html`, adicione-o à Staging Area e faça o primeiro commit da feature:

```bash
echo "<h1>Perfil do Usuario</h1>" > perfil.html
git add perfil.html
git commit -m "feat: cria estrutura basica da pagina de perfil"
```

#### Etapa B: Adicionando a estilização CSS

Agora crie o arquivo `estilos-perfil.css` e registre um segundo commit focado apenas no estilo:

```bash
echo "h1 { color: #2563eb; font-family: sans-serif; }" > estilos-perfil.css
git add estilos-perfil.css
git commit -m "style: adiciona estilos visuais ao perfil do usuario"
```

> [!NOTE]
> No Windows PowerShell 5.1, você pode criar esses arquivos com `Set-Content -Path perfil.html -Value "<h1>Perfil do Usuario</h1>" -Encoding UTF8` (e o mesmo para `estilos-perfil.css`) para garantir codificação UTF-8 limpa.

Confira o histórico da sua branch:

```bash
git log --oneline
```

Saída esperada:

```console
f4e8a21 (HEAD -> feat/perfil-usuario) style: adiciona estilos visuais ao perfil do usuario
c9d3b10 feat: cria estrutura basica da pagina de perfil
a1b2c3d (main) chore: inicializa repositorio
```

---

### 4. Voltando para a `main` para integrar

Com a funcionalidade pronta e validada na sua mesa de testes, volte para a linha de produção (`main`):

```bash
git switch main
```

Observe que, ao voltar para a `main`, os arquivos `perfil.html` e `estilos-perfil.css` "desaparecem" temporariamente da pasta — eles continuam seguros dentro dos commits da `feat/perfil-usuario`.

---

### 5. Executando o merge (`git merge`)

Agora traga os commits da `feat/perfil-usuario` para dentro da `main`:

```bash
git merge feat/perfil-usuario
```

Como a `main` não recebeu novos commits enquanto você trabalhava, o Git executa um **Fast-Forward** (apenas avança o ponteiro da `main` até o commit mais recente):

```console
Updating a1b2c3d..f4e8a21
Fast-forward
 estilos-perfil.css | 1 +
 perfil.html        | 1 +
 2 files changed, 2 insertions(+)
 create mode 100644 estilos-perfil.css
 create mode 100644 perfil.html
```

---

### 6. Removendo a branch finalizada com segurança (`git branch -d`)

Depois que a funcionalidade já foi integrada na `main`, é boa prática remover a branch local que cumpriu seu papel:

```bash
git branch -d feat/perfil-usuario
```

> [!TIP]
> **Rede de segurança do Git:** a flag `-d` (minúscula) só permite apagar a branch se ela **já tiver sido mesclada**. Se houver commits não integrados, o Git bloqueia a exclusão e avisa você para evitar perda acidental de código.

---

## 🔧 Resolução de Problemas Comuns

| Sintoma | Causa provável | Como resolver |
| :--- | :--- | :--- |
| `fatal: 'origin' does not appear to be a git repository` no `git pull` | O repositório é apenas local e ainda não tem remoto configurado | Pule o `git pull` neste laboratório local (você aprenderá a conectar remotos na trilha de GitHub). |
| `error: Your local changes would be overwritten by checkout` ao usar `git switch` | Há alterações não commitadas que colidem com a branch de destino | Faça commit das alterações na branch atual ou guarde-as com `git stash` (veja o [Guia 06](./guia-06-pausando-e-resgatando-trabalho-com-stash.md)). |
| `error: The branch 'feat/...' is not fully merged` no `git branch -d` | A branch tem commits que ainda não estão na `main` | Faça o `git merge` antes de deletar — ou, se quiser realmente descartar o experimento, use `-D` (maiúsculo) com cuidado. |

---

## 🧠 Desafio de Fixação

**Cenário:** Você está no meio do desenvolvimento na branch `feat/perfil-usuario` e percebe que precisa corrigir um erro urgente de digitação no `README.md`. Qual é a melhor atitude alinhada às boas práticas de versionamento?

- [ ] **Opção A:** Fazer a correção do `README.md` ali mesmo na `feat/perfil-usuario`, junto com o código do perfil, e commitar tudo junto.
- [ ] **Opção B:** Salvar ou guardar o trabalho atual, alternar para a `main` (e criar uma branch `docs/correcao-readme` ou `fix/correcao-readme`), fazer o commit isolado e depois voltar para a `feat/perfil-usuario`.
- [ ] **Opção C:** Deletar a branch `feat/perfil-usuario` para recomeçar do zero.

<details>
<summary>Ver resposta</summary>

**Resposta correta: Opção B!**

Manter responsabilidades isoladas facilita a revisão de código (*Code Review*), mantém o histórico legível e permite reverter uma alteração sem afetar a outra.

</details>

---

## ✅ Checklist de Conclusão

- [ ] Garanti que estava na `main` antes de criar a nova branch
- [ ] Criei a branch padronizada com `git switch -c feat/perfil-usuario`
- [ ] Criei `perfil.html` e `estilos-perfil.css` em dois commits atômicos separados
- [ ] Voltei para a `main` com `git switch main`
- [ ] Mesclei a funcionalidade com `git merge feat/perfil-usuario`
- [ ] Removi a branch finalizada com `git branch -d feat/perfil-usuario`

---

## 🔗 Referências

- [Documentação oficial do Git — `git-switch`](https://git-scm.com/docs/git-switch)
- [Documentação oficial do Git — `git-branch`](https://git-scm.com/docs/git-branch)
- [Documentação oficial do Git — `git-merge`](https://git-scm.com/docs/git-merge)

---

[⬅️ Anterior: Guia 01 — Primeiro Repositório](./guia-01-iniciando-seu-primeiro-repositorio.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 03 — Conflitos de Merge ➡️](./guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md)
