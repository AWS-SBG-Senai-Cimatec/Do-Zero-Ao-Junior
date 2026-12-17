# 03. git merge — Mesclagem de Branches

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Ramificação](./README.md)

## 🎯 O que faz

O comando `git merge` integra o histórico de alterações de outra branch (branch de origem) para dentro da branch em que você está posicionado no momento (branch de destino). Dependendo do histórico, o Git realiza um avanço direto (*Fast-Forward*) ou cria um novo commit de mesclagem (*3-way merge*) unindo os dois caminhos.

> [!NOTE]
> **Na analogia do livro:** o `git merge` é o momento em que o rascunho foi aprovado e você incorpora aquelas páginas de volta ao livro principal. Se duas pessoas editaram exatamente a mesma frase em rascunhos diferentes, o Git pausa e pede que você decida qual texto final deve prevalecer (conflito de merge).

---

## 🗺️ Visualização: Fast-Forward vs. Commit de Merge

```mermaid
gitGraph
    commit id: "a1b2c3d"
    branch feat/header
    checkout feat/header
    commit id: "d4e5f6a"
    commit id: "e4f5a6b"
    checkout main
    commit id: "9c8b7a6"
    merge feat/header id: "f1a2b3c (merge)"
```

- **Fast-Forward:** ocorre quando a branch principal (`main`) não recebeu novos commits desde que a feature foi criada — o Git apenas move o ponteiro para frente.
- **3-Way Merge (ou `--no-ff`):** ocorre quando ambas as branches evoluíram (ou quando você força com `--no-ff`) — o Git cria um commit de união com dois pais.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git merge [flags] <branch-de-origem>
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git merge <branch>` | Mescla `<branch>` na branch atual (usa *Fast-Forward* se possível). | Uso padrão para integrar uma branch local. |
| `--no-ff` | Impede *Fast-Forward* e força a criação de um commit de merge explícito. | Para preservar no gráfico histórico o agrupamento de uma feature inteira. |
| `--squash` | Agrupa todas as alterações da outra branch na *staging area* sem criar o commit automaticamente. | Quando quer condensar vários commits de rascunho em um único commit limpo (seguido de `git commit`). |
| `--abort` | Cancela uma mesclagem em andamento que gerou conflitos e restaura o estado anterior. | Quando o conflito ficou complexo e você quer recomeçar com calma. |

---

## 💻 Exemplos Práticos e Saída Esperada

### 1. Merge Fast-Forward (sem divergência)

```bash
# Garanta que está na branch de destino
git switch main

# Traz as alterações de 'branch-secundaria' para 'main'
git merge branch-secundaria
```

**Saída esperada:**

```console
Updating a1b2c3d..e4f5a6b
Fast-forward
 index.html | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

- `Updating a1b2c3d..e4f5a6b`: indica o avanço do ponteiro do commit `a1b2c3d` até `e4f5a6b`.
- `Fast-forward`: o Git apenas avançou o ponteiro da `main`, pois não havia commits concorrentes.

### 2. Merge com commit explícito (`--no-ff`)

```bash
# Força a criação de um commit de união no histórico
git merge --no-ff branch-secundaria
```

**Saída esperada:**

```console
Merge made by the 'ort' strategy.
 index.html | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

- `Merge made by the 'ort' strategy`: informa a estratégia padrão do Git usada para gerar um commit dedicado de mesclagem.

### 3. Merge condensado (`--squash`)

```bash
# Traz todas as mudanças da branch para a staging area sem fazer commit automático
git merge --squash feat/ajuste-layout

# Registra tudo em um único commit limpo
git commit -m "feat: ajusta layout responsivo do cabecalho"
```

### 4. Resolvendo Conflitos de Merge (Passo a Passo)

Quando duas branches modificam as mesmas linhas do mesmo arquivo, o Git pausa o merge e marca o arquivo afetado:

```console
Auto-merging index.html
CONFLICT (content): Merge conflict in index.html
Automatic merge failed; fix conflicts and then commit the result.
```

Dentro do arquivo em conflito, o Git insere marcadores:

```html
<<<<<<< HEAD
<h1>Bem-vindo ao Portal</h1>
=======
<h1>Bem-vindo à Plataforma</h1>
>>>>>>> feat/novo-titulo
```

**Passo a passo para resolver:**
1. **Edite o arquivo** escolhendo o conteúdo final desejado e **remova completamente** as linhas de marcação (`<<<<<<<`, `=======`, `>>>>>>>`).
2. **Marque o arquivo como resolvido** adicionando-o à *staging area*:
   ```bash
   git add index.html
   ```
3. **Conclua o merge** criando o commit final:
   ```bash
   git commit
   ```

*(Se preferir desistir e voltar exatamente ao estado anterior ao merge, execute `git merge --abort` — o comando não retorna texto em caso de sucesso.)*

### 🔍 Explicação Palavra a Palavra

- **`merge`**: Significa **fundir**, **mesclar** ou **unir**. Traz o histórico da outra branch para a branch ativa.
- **`--no-ff`** *(no fast-forward)*: Garante a criação de um commit de mesclagem visível no histórico, mesmo quando seria possível apenas avançar o ponteiro.
- **`--squash`**: Comprime todos os commits da branch secundária em um único conjunto de alterações na *staging area*, pronto para um commit único.
- **`--abort`**: Cancela a operação de mesclagem em conflito e restaura o repositório ao estado anterior.

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **Sempre rode `git status` antes do merge:** certifique-se de que o diretório de trabalho está limpo e que você está posicionado na branch de **destino** (ex.: `main`) antes de puxar a branch de origem.

> [!IMPORTANT]
> **Teste após resolver conflitos:** depois de editar os marcadores de conflito e rodar `git add`, execute os testes ou rode a aplicação antes de finalizar o `git commit` para garantir que a junção não quebrou nada.

> [!WARNING]
> **Não esqueça de limpar branches já mescladas:** após integrar uma feature com sucesso, você pode excluir a branch local com segurança usando `git branch -d <branch>`.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-merge` (git-scm.com)](https://git-scm.com/docs/git-merge)
- [Estratégias de Integração: Merge vs. Rebase](../../conceitos/07-estrategias-de-integracao-merge-vs-rebase.md)
- [Guia 03: Resolvendo Conflitos de Merge Passo a Passo](../../guias/guia-03-resolvendo-conflitos-de-merge-passo-a-passo.md)

---

[⬅️ Anterior: 02. git switch e checkout](./02-git-switch-e-checkout.md) | [📚 Índice da Categoria](./README.md) | [Próximo: Sincronização ➡️](../sincronizacao/README.md)
