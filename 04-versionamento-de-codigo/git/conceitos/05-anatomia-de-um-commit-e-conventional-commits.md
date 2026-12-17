# 05. Anatomia de um Commit e Conventional Commits

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Conceitos](./README.md)

Ao rodar `git commit`, o Git pega tudo o que está na *Staging Area* e grava como um **commit** no histórico. O comando `git log` exibe exatamente essa sequência de snapshots. Para deixar os exemplos bem concretos, vamos acompanhar um projeto do dia a dia: o **site de receitas da família**.

```bash
git log --oneline
```

```text
3b7e5d1 fix: corrige a quantidade de açúcar do brigadeiro
a41c9e0 feat: adiciona a receita de bolo de cenoura
c08f2b4 chore: cria a estrutura inicial do site
```

Cada linha representa um commit com seu hash abreviado e sua mensagem. Quanto mais claros forem os commits, mais fácil será revisar código, entender decisões antigas ou desfazer um bug em produção.

---

## 1. Anatomia Interna de um Commit

Você pode inspecionar o conteúdo bruto de um commit usando `git cat-file`:

```bash
git cat-file -p HEAD
```

```text
tree 9f2c1a7d4e8b3c5a6f0d1e2b3a4c5d6e7f8a9b0c
parent a41c9e0d5b8f3c2e7a6d1b0f4e9c8a7d3b2f1e60
author Cate <cate@exemplo.com> 1760448000 -0300
committer Cate <cate@exemplo.com> 1760448000 -0300

fix: corrige a quantidade de açúcar do brigadeiro
```

Visualmente, o commit conecta metadados, a árvore de arquivos (`tree`) e o commit anterior (`parent`):

```mermaid
flowchart LR
    C["commit 3b7e5d1 (autor: Cate, msg: fix brigadeiro)"]
    T["tree 9f2c1a7 (foto dos arquivos)"]
    P["commit a41c9e0 (commit pai)"]
    B1["blob: receitas/brigadeiro.md"]
    B2["blob: README.md"]

    C -->|tree| T
    C -->|parent| P
    T --> B1
    T --> B2
```

### Os 5 Elementos de um Commit

1. **Hash:** o "número de série" do commit (40 caracteres hexadecimais no SHA-1), calculado a partir de todo o conteúdo acima. Na prática, a forma abreviada funciona nos comandos (`git show 3b7e5d1`).
2. **Tree:** aponta para a pasta raiz do snapshot naquele instante.
3. **Autor e data:** quem escreveu a alteração (`author`) e quando ela foi feita, em timestamp Unix + fuso horário (`1760448000 -0300`), que o `git log` traduz para uma data legível.
4. **Mensagem explicativa:** vem logo após a linha em branco. A primeira linha é o **resumo** e o restante (opcional) é o **corpo**.
5. **Ponteiro para o commit pai (`parent`):** liga cada commit ao anterior, formando a linha do tempo. O primeiro commit do repositório não tem pai, e um commit de merge tem dois (ou mais).

> [!NOTE]
> **Por que o `parent` importa tanto?** Como o hash de um commit é calculado usando inclusive o hash do `parent`, alterar um commit antigo muda o hash dele e, em efeito dominó, o hash de **todos os commits posteriores**.

---

## 2. Princípio do Commit Atômico

Um **commit atômico** guarda uma **única mudança lógica e completa**, focada em um só assunto.

Um ótimo termômetro para detectar um commit misturado é ler a mensagem: se você precisou usar a palavra **"e"** para ligar ações diferentes, provavelmente há assuntos misturados que deveriam estar separados.

```text
# Misturado: um único commit com três assuntos diferentes
feat: adiciona bolo de cenoura, corrige o açúcar do brigadeiro e atualiza o README

# Atômico: três commits pequenos, um assunto em cada
feat: adiciona a receita de bolo de cenoura
fix: corrige a quantidade de açúcar do brigadeiro
docs: explica no README como enviar uma receita nova
```

### Por que commits pequenos e focados ajudam?

| Situação | Vantagem do Commit Atômico |
| :--- | :--- |
| **Revisão de código** | Quem revisa analisa uma mudança por vez, com contexto claro. |
| **Reversão de bugs** | `git revert <hash>` desfaz só o problema, sem desfazer outras entregas junto. |
| **Localização de bugs** | `git bisect` encontra o commit exato que introduziu o erro com muito mais precisão. |

> [!TIP]
> Se você editou **um mesmo arquivo** para dois assuntos diferentes, use `git add -p` (*patch mode*) para escolher trecho por trecho o que vai entrar em cada commit.

---

## 3. Conventional Commits e Boas Práticas

O **[Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/)** é uma convenção semântica adotada pela indústria para mensagens de commit. Com ela, tanto pessoas quanto ferramentas de automação (como geradores de *changelog* e *releases*) leem o histórico da mesma forma.

### 3.1 Estrutura Sintática

```text
<tipo>[escopo opcional][!]: <descrição curta>

[corpo opcional — explica o PORQUÊ da mudança]

[rodapé(s) opcional(is) — ex.: BREAKING CHANGE: ... ou Closes #42]
```

### 3.2 Tipos Principais

| Tipo | Quando usar | Exemplo |
| :--- | :--- | :--- |
| `feat` | Nova funcionalidade para o usuário | `feat: adiciona a receita de bolo de cenoura` |
| `fix` | Correção de bug | `fix: corrige a quantidade de açúcar do brigadeiro` |
| `docs` | Alteração apenas na documentação | `docs: explica no README como enviar uma receita nova` |
| `style` | Formatação e estilo, sem mudar comportamento | `style: padroniza os títulos das receitas` |
| `refactor` | Reorganização de código sem nova feature nem fix | `refactor: separa as receitas em pastas por categoria` |
| `perf` | Melhoria de desempenho | `perf: otimiza o carregamento das imagens das receitas` |
| `test` | Adição ou ajuste de testes | `test: valida se toda receita possui lista de ingredientes` |
| `build` | Alterações no sistema de build ou dependências externas | `build: atualiza versão do bundler de imagens` |
| `ci` | Mudanças em arquivos e scripts de CI/CD (ex.: GitHub Actions) | `ci: adiciona verificação automática de links no workflow` |
| `chore` | Manutenção e tarefas auxiliares que não alteram código de produção | `chore: renomeia arquivos de fotos para letras minúsculas` |

### 3.3 Escopo Opcional

O escopo vai entre parênteses logo após o tipo e indica qual parte do projeto foi afetada:

```text
feat(sobremesas): adiciona o pudim de leite
fix(salgados): corrige o tempo de forno da coxinha
docs(readme): inclui seção de contato
```

### 3.4 Quebras de Compatibilidade (*Breaking Changes*)

Uma **breaking change** é uma mudança que quebra compatibilidade com versões anteriores e exige adaptação de quem usa o projeto. Ela deve ser sinalizada com:

- `!` logo após o tipo (ou escopo); **e/ou**
- um rodapé iniciado por `BREAKING CHANGE:`.

```text
feat(receitas)!: troca as medidas de xícara por gramas

BREAKING CHANGE: todas as receitas agora usam gramas como unidade padrão.
```

> [!IMPORTANT]
> **Conexão com Versionamento Semântico (`MAJOR.MINOR.PATCH`):**
> - `fix` → incrementa **PATCH** (`1.0.0` → `1.0.1`)
> - `feat` → incrementa **MINOR** (`1.0.0` → `1.1.0`)
> - `BREAKING CHANGE` / `!` → incrementa **MAJOR** (`1.0.0` → `2.0.0`)

### 3.5 Redação do Verbo: Inglês vs. Português (PT-BR)

- **Em inglês**, a convenção clássica usa o **imperativo** (*"add"*, *"fix"*, *"remove"*), completando a frase *"If applied, this commit will..."*.
- **Em português (PT-BR)**, o imperativo puro soa estranho em alguns verbos (*"adicione"*, *"corrija"*). Por isso, equipes brasileiras costumam adotar um destes dois padrões — o mais importante é **manter consistência no time**:
  - **Presente do indicativo (3ª pessoa):** *"adiciona"*, *"corrige"*, *"remove"* (completa *"Este commit..."*).
  - **Infinitivo:** *"adicionar"*, *"corrigir"*, *"remover"* (completa *"Se aplicado, este commit irá..."*).
- **Evite** passado (*"adicionei"*, *"corrigido"*), gerúndio (*"adicionando"*) e mensagens vagas (*"ajustes"*, *"wip"*, *"final"*).

### 3.6 Outras Boas Práticas

1. Mantenha o resumo curto (até **50–72 caracteres**) e **sem ponto final**.
2. Deixe uma **linha em branco** entre o resumo e o corpo.
3. Use o corpo para explicar o **porquê** da mudança — o **o quê** já está no `git diff`.
4. Use o rodapé para vincular Issues, como `Closes #42` ou `Refs #18`.

---

## ✅ Checklist de Revisão

- [ ] Sei listar os elementos internos de um commit (`tree`, `parent`, `author`, `committer`, data e mensagem) e explicar por que o `parent` afeta o hash.
- [ ] Entendo o conceito de **commit atômico** e sei usar `git add -p` para separar mudanças de assuntos distintos.
- [ ] Conheço a estrutura do **Conventional Commits** (`<tipo>[escopo][!]: <descrição>`) e os principais tipos (`feat`, `fix`, `docs`, `refactor`, `perf`, `build`, `ci`, `chore`).
- [ ] Sei como sinalizar uma *breaking change* e como ela se relaciona com o versionamento semântico.

---

## 📚 Referências

- [Conventional Commits 1.0.0 (PT-BR)](https://www.conventionalcommits.org/pt-br/v1.0.0/)
- [Pro Git Book (PT-BR) — Objetos do Git (Objetos Commit)](https://git-scm.com/book/pt-br/v2/Funcionamento-Interno-do-Git-Objetos-do-Git)
- [Semantic Versioning 2.0.0 (PT-BR)](https://semver.org/lang/pt-BR/)

---

[⬅️ Anterior: 04. Configuração, Rastreabilidade e Identidade](./04-configuracao-rastreabilidade-e-identidade.md) | [📚 Índice de Conceitos](./README.md) | [Próximo: 06. Branches e Ponteiros (HEAD) ➡️](./06-branches-e-ponteiros-head.md)
