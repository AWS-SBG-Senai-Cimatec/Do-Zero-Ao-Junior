# 04. Fork e Contribuição Open Source

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Conceitos](./README.md)

Quando você trabalha em um repositório da sua equipe, normalmente já tem permissão para criar branches e enviar código. Mas como contribuir com um projeto público de outra pessoa ou organização — como um framework famoso ou uma biblioteca Open Source — se você **não tem permissão de escrita** no repositório original?

É para isso que existe o **Fork**.

---

## 1. O que é um Fork?

Imagine que você foi a um restaurante e experimentou um prato maravilhoso. Você pede a receita ao chef, e ele entrega uma **cópia idêntica** para você levar para casa e guardar no seu próprio caderno de receitas.

A partir desse momento, a cópia no seu caderno é sua:
- você pode adicionar mais tempero;
- pode trocar ingredientes;
- pode testar variações livremente.

**Nada do que você alterar no seu caderno modifica o cardápio original do restaurante.** E, se você descobrir uma melhoria incrível, pode voltar ao chef e sugerir que ele inclua sua ideia na receita oficial.

> [!NOTE]
> **Em resumo:** Um **Fork** é uma cópia completa de um repositório remoto de outra pessoa ou organização criada diretamente na **sua própria conta do GitHub**. Nessa cópia, você tem controle total para experimentar, criar branches e fazer commits.

---

## 2. Fork vs. Clone

Uma confusão muito comum no início é misturar **Fork** com **Clone**. Apesar de ambos criarem cópias, eles atuam em camadas diferentes:

| Conceito | Onde acontece? | O que faz na prática? |
| :--- | :--- | :--- |
| **Fork** | **Na nuvem** *(GitHub → GitHub)* | Copia o repositório de outra pessoa/organização para a **sua conta no GitHub**. |
| **Clone** | **Localmente** *(GitHub → Seu PC)* | Baixa um repositório da nuvem (seu ou de terceiros) para o **seu computador**. |

### 🧠 Desafio de Fixação

**Cenário:** Você quer contribuir com um projeto Open Source chamado `super-dev-tools`. Você acessa o repositório original no GitHub e quer trabalhar no código no seu computador.

Coloque na ordem correta as ações abaixo:
- **Ação A:** Executar `git clone` no terminal para baixar o código.
- **Ação B:** Clicar no botão **Fork** na página do repositório original no GitHub.
- **Ação C:** Criar uma nova branch e fazer suas alterações no editor.

<details>
<summary>Ver resposta</summary>

1. **1º passo — Ação B:** Criar o **Fork** no GitHub para ter sua própria cópia na nuvem.
2. **2º passo — Ação A:** Executar `git clone` do **seu Fork** para o seu computador.
3. **3º passo — Ação C:** Criar uma branch e desenvolver suas alterações localmente.

</details>

---

## 3. A Dinâmica do Open Source (Fork + PR)

O ecossistema Open Source funciona em um ciclo de 4 passos bem definidos:

```mermaid
flowchart LR
    Orig["Repositório Original<br/>(upstream)"] -- "1. Fork (na nuvem)" --> Fork["Seu Fork no GitHub<br/>(origin)"]
    Fork -- "2. git clone" --> Local["Seu Computador<br/>(Local)"]
    Local -- "3. git push" --> Fork
    Fork -- "4. Pull Request" --> Orig
```

1. **Fork:** você copia o repositório original para a sua conta do GitHub.
2. **Clone:** você baixa o seu Fork para o computador e cria uma branch para trabalhar.
3. **Push:** você envia seus commits do computador para o **seu Fork** (`origin`).
4. **Pull Request:** você abre um PR partindo da branch do **seu Fork** em direção à branch principal do **repositório original** (`upstream`).

---

## 4. Sincronizando seu Fork: `origin` vs. `upstream`

Enquanto você trabalha, o repositório original continua recebendo commits de outras pessoas. Para manter seu Fork atualizado e evitar conflitos, existem dois caminhos:

### Pela interface do GitHub
Na página do seu Fork, clique em **Sync fork → Update branch** para trazer automaticamente as novidades do projeto original para a sua branch principal.

### Pelo terminal (`origin` e `upstream`)
Por convenção, chamamos o **seu Fork** de `origin` e o **repositório original** de `upstream`:

```bash
# 1. Adicionar o repositório original como remoto "upstream" (feito apenas uma vez)
git remote add upstream https://github.com/organizacao/projeto-original.git

# 2. Conferir os remotos configurados
git remote -v

# 3. Buscar atualizações do projeto original e atualizar sua main local
git fetch upstream
git switch main
git merge upstream/main

# 4. Enviar a main atualizada para o seu Fork no GitHub
git push origin main
```

> [!TIP]
> Antes de começar uma nova tarefa em um Fork, sempre sincronize sua branch `main` com o `upstream` e crie a nova branch a partir dela.

---

## 5. Regras de Visibilidade de um Fork

Uma dúvida frequente sobre segurança e privacidade é se é possível criar um Fork privado de um projeto público.

> [!IMPORTANT]
> **Regra do GitHub:** O Fork de um repositório **público** é **sempre público** — não é possível torná-lo privado pela interface. Da mesma forma, o Fork de um repositório **privado** nasce privado e herda restrições de acesso do repositório original.

Se você precisa de uma cópia privada de um código aberto (respeitando a licença do projeto), deve criar um novo repositório privado vazio e importar/duplicar o código via `git clone` + `git push`, em vez de usar o botão Fork.

---

## 6. Boas Práticas ao Trabalhar com Fork

- **Leia o `CONTRIBUTING.md`:** projetos Open Source costumam ter regras claras de estilo, testes e padrão de commits.
- **Trabalhe sempre em uma branch separada:** evite fazer commits direto na `main` do seu Fork — isso facilita sincronizar com o `upstream` e abrir vários PRs independentes.
- **Não faça Fork sem necessidade:** se você já tem permissão de escrita no repositório da sua equipe ou empresa, crie branches diretamente nele.

---

## ✅ Checklist de Revisão

- [ ] Entendo a diferença prática entre **Fork** (nuvem) e **Clone** (local).
- [ ] Sei o papel dos remotos `origin` (meu Fork) e `upstream` (repositório original).
- [ ] Sei sincronizar meu Fork tanto pelo botão **Sync fork** quanto pelo terminal.
- [ ] Sei que um Fork de repositório público é sempre público.
- [ ] Crio uma branch específica antes de abrir um PR para o repositório original.

---

## 📚 Referências

- [GitHub Docs: Sobre forks](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks)
- [GitHub Docs: Sincronizando um fork](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)
- [GitHub Docs: Configurando um repositório remoto para um fork](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/working-with-forks/configuring-a-remote-repository-for-a-fork)

---

[⬅️ Anterior: 03. Pull Requests](03-pull-requests.md) | [📚 Índice](./README.md) | [Próximo: 05. Code Review ➡️](05-code-review.md)
