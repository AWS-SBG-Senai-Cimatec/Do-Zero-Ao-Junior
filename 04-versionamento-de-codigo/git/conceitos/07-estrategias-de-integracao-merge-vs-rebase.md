# 07. Estratégias de Integração: Merge vs. Rebase

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Conceitos](./README.md)

Quando duas branches evoluem em paralelo, chega o momento de integrar o trabalho de uma na outra. O Git oferece duas estratégias principais para isso:

- **Merge:** une as duas linhas de histórico preservando a ramificação.
- **Rebase:** reaplica os commits de uma branch no topo de outra, criando um histórico linear.

O **conteúdo final dos arquivos** é exatamente o mesmo nas duas abordagens — o que muda é **como o histórico fica registrado**. Nos diagramas abaixo, `A` e `B` formam a base comum, `C` e `D` são commits da `feature` e `E` é um novo commit na `main`.

---

## 1. Estratégias de Merge

O comando básico é o mesmo para Fast-Forward e 3-Way Merge — o Git decide qual aplicar de acordo com o formato do histórico:

```bash
git switch main
git merge feature
```

### 1.1 Fast-Forward Merge

Ocorre quando a `main` **não recebeu nenhum commit novo** desde que a `feature` foi criada. Como não houve divergência, o Git apenas move o ponteiro da `main` para a frente. **Nenhum commit novo é criado.**

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    commit id: "D"
```

Depois do `git merge feature`, a `main` aponta diretamente para `D`, mantendo o histórico linear: `A ← B ← C ← D`.

### 1.2 3-Way Merge (com Merge Commit)

Acontece quando as duas branches **avançaram separadamente**. O Git compara três pontos: o último ancestral comum (`B`) e as pontas das duas branches (`E` e `D`). A partir disso, cria um **merge commit** (`M`) que possui **dois pais**.

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    commit id: "D"
    checkout main
    commit id: "E"
    merge feature id: "M"
```

O commit `M` tem `E` (da `main`) e `D` (da `feature`) como pais. O histórico registra fielmente o que aconteceu: duas linhas paralelas que se encontraram.

### 1.3 Variações Muito Usadas no Mercado: `--no-ff` e `--squash`

- **`git merge --no-ff feature` (*No Fast-Forward*):** força a criação de um *merge commit* mesmo quando um Fast-Forward seria possível. Muito usado por equipes que querem enxergar claramente no histórico onde cada *feature* começou e foi integrada.
- **`git merge --squash feature`:** pega todas as alterações de `C` e `D`, aplica na *Staging Area* da `main` **sem criar o commit automaticamente**, permitindo gravar tudo em um único commit limpo (ideal quando a branch de feature tem vários commits de "wip" ou ajustes pequenos).

```bash
# Integra todos os commits da feature em um único commit limpo na main
git switch main
git merge --squash feature
git commit -m "feat: adiciona fluxo completo de sobremesas"
```

### 1.4 Resolvendo Conflitos de Merge

Se as duas branches alteraram a **mesma linha** do mesmo arquivo, o Git não decide sozinho. Ele pausa o merge e marca as duas versões dentro do arquivo:

```text
<<<<<<< HEAD
versão da branch atual (main)
=======
versão da branch que está sendo integrada (feature)
>>>>>>> feature
```

Para resolver:

1. Edite o arquivo escolhendo (ou combinando) o código que deve ficar.
2. Remova completamente os marcadores (`<<<<<<<`, `=======` e `>>>>>>>`).
3. Marque o arquivo como resolvido com `git add <arquivo>`.
4. Conclua o merge com `git commit`.

> [!TIP]
> Se quiser desistir do merge no meio de um conflito e voltar tudo ao estado anterior, rode `git merge --abort`.

---

## 2. Rebase Linear

O **rebase** move a base da sua branch para a ponta de outra branch, reaplicando seus commits um por um e deixando o histórico totalmente linear:

```bash
git switch feature
git rebase main
```

**Antes do rebase** (a `feature` saiu de `B`, enquanto a `main` avançou até `E`):

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    commit id: "D"
    checkout main
    commit id: "E"
```

**Depois do rebase** (a `feature` agora parte de `E` com novos commits `C2` e `D2`):

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    commit id: "E"
    branch feature
    checkout feature
    commit id: "C2"
    commit id: "D2"
```

### O que o Git faz por baixo dos panos

1. Localiza o ancestral comum (`B`).
2. Salva temporariamente as alterações de `C` e `D`.
3. Move a base da `feature` para o commit `E`.
4. Reaplica as alterações uma de cada vez, criando novos commits (`C2` e `D2`).

Os commits `C2` e `D2` possuem o mesmo conteúdo de `C` e `D`, mas **hashes diferentes**, porque o `parent` mudou. É por isso que dizemos que o rebase **reescreve o histórico**.

Para finalizar a integração na `main`, basta um Fast-Forward limpo:

```bash
git switch main
git merge feature
```

> [!NOTE]
> **Conflitos no rebase:** como os commits são reaplicados um a um, você pode precisar resolver conflitos em cada etapa. Após corrigir e rodar `git add <arquivo>`, avance com `git rebase --continue` (ou cancele tudo com `git rebase --abort`).

---

## 3. Comparativo Prático: Merge vs. Rebase

| Critério | Merge | Rebase |
| :--- | :--- | :--- |
| **Formato do histórico** | Factual, preserva ramificações e merge commits | Limpo e estritamente linear |
| **Commits originais** | Mantidos intactos | Reescritos com novos hashes |
| **Leitura do `git log`** | Mais ramificado em projetos movimentados | Linha reta, fácil de acompanhar |
| **Conflitos** | Resolvidos de uma só vez no merge commit | Podem surgir em cada commit reaplicado |
| **Segurança** | Não destrutivo | Reescreve histórico; exige atenção |
| **Uso típico** | Integrar branches compartilhadas e Pull Requests | Atualizar uma branch pessoal com a `main` |

---

## 4. A Regra de Ouro do Rebase

> [!CAUTION]
> **NUNCA faça rebase em branches públicas ou compartilhadas com outras pessoas (como `main` ou uma branch em que colegas também estão commitando).**

Como o rebase cria novos commits e descarta os antigos, quem já tinha baixado os commits originais passa a ter um histórico divergente:

1. Alguém faz rebase da branch compartilhada e força o envio ao remoto.
2. O servidor passa a ter os novos commits (`C2` e `D2`).
3. Colegas continuam trabalhando em cima dos commits antigos (`C` e `D`).
4. Na próxima sincronização, o Git enxerga duas versões do mesmo trabalho, gerando conflitos repetidos e commits duplicados.

### Atualizando uma Branch Pessoal Após Rebase: `--force-with-lease`

Se você fez rebase em uma **branch pessoal** que já tinha sido enviada ao remoto (por exemplo, para atualizar seu Pull Request), um `git push` comum será rejeitado porque o histórico mudou.

Em vez de usar `git push --force` (que sobrescreve o remoto cegamente), use sempre **`--force-with-lease`**:

```bash
git push --force-with-lease
```

O `--force-with-lease` verifica antes se ninguém enviou commits novos para aquela branch remota desde a sua última sincronização. Se alguém tiver enviado algo, o Git bloqueia o push e protege o trabalho do colega.

---

## ✅ Checklist de Revisão

- [ ] Sei diferenciar **Fast-Forward Merge**, **3-Way Merge**, `--no-ff` e `--squash`.
- [ ] Entendo como o **Rebase** reescreve o histórico criando novos hashes para os commits reaplicados.
- [ ] Sei resolver um conflito básico e cancelar uma operação em andamento (`--abort`).
- [ ] Conheço a **Regra de Ouro do Rebase** e sei por que usar `git push --force-with-lease` em vez de `--force`.

---

## 📚 Referências

- [Pro Git Book (PT-BR) — Branching Básico e Merge](https://git-scm.com/book/pt-br/v2/Branches-no-Git-Branching-B%C3%A1sico-e-Merge)
- [Pro Git Book (PT-BR) — Rebase](https://git-scm.com/book/pt-br/v2/Branches-no-Git-Rebase)
- [Documentação Oficial — `git merge`](https://git-scm.com/docs/git-merge)

---

[⬅️ Anterior: 06. Branches e Ponteiros (HEAD)](./06-branches-e-ponteiros-head.md) | [📚 Índice de Conceitos](./README.md) | [Próximo: 08. O Arquivo .gitignore ➡️](./08-o-arquivo-gitignore.md)
