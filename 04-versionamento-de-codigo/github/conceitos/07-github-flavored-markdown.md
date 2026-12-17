# 07. GitHub Flavored Markdown (GFM)

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Conceitos](./README.md)

O **Markdown** é uma linguagem de marcação leve: você escreve texto simples com alguns caracteres especiais e ele é renderizado com títulos, listas, tabelas e blocos de código. O **GitHub Flavored Markdown (GFM)** é a extensão oficial usada pelo GitHub, acrescentando recursos como tabelas, listas de tarefas interativas, alertas visuais e diagramas Mermaid.

O GFM funciona em arquivos `.md` (como o `README.md`), descrições e comentários de Issues e Pull Requests, Discussions e Wikis.

---

## 1. Texto Básico

### Títulos (Headings)

Use `#` no início da linha para definir a hierarquia de títulos (de `#` até `######`). Quanto mais `#`, menor o nível do subtítulo:

```markdown
# Título Principal (nível 1)
## Seção (nível 2)
### Subseção (nível 3)
```

| Sintaxe | Nível | Uso recomendado |
| :--- | :---: | :--- |
| `# Título` | H1 | Título principal da página (use apenas um por arquivo) |
| `## Seção` | H2 | Grandes seções do documento |
| `### Subseção` | H3 | Subtópicos dentro de uma seção |

### Ênfase

| Você escreve | Resultado |
| :--- | :--- |
| `**negrito**` | **negrito** |
| `*itálico*` ou `_itálico_` | *itálico* |
| `***negrito e itálico***` | ***negrito e itálico*** |
| `~~tachado~~` | ~~tachado~~ |
| `` `código em linha` `` | `código em linha` |

### Links, Imagens, Citações e Divisórias

```markdown
[GitHub Docs](https://docs.github.com/pt)

![Diagrama da arquitetura](caminho/da/imagem.png)

> Isto é uma citação em bloco.

---
```

> [!TIP]
> Sempre preencha o **texto alternativo** (`alt`) das imagens. Ele melhora a acessibilidade para leitores de tela e aparece caso a imagem falhe ao carregar.

---

## 2. Listas

```markdown
- Item sem ordem
- Outro item
  - Subitem (dois espaços de recuo)

1. Primeiro passo
2. Segundo passo
3. Terceiro passo
```

Resultado:

- Item sem ordem
- Outro item
  - Subitem

1. Primeiro passo
2. Segundo passo
3. Terceiro passo

---

## 3. Tabelas

Use `|` para separar colunas e hífens (`---`) abaixo do cabeçalho. Para controlar o alinhamento, adicione dois-pontos: `:---` (esquerda), `:---:` (centro) e `---:` (direita).

```markdown
| Comando | Alinhamento | Exemplo |
| :--- | :---: | ---: |
| `git add` | centro | 1 |
| `git commit` | centro | 2 |
```

Resultado:

| Comando | Alinhamento | Exemplo |
| :--- | :---: | ---: |
| `git add` | centro | 1 |
| `git commit` | centro | 2 |

---

## 4. Listas de Tarefas (Task Lists)

As **task lists** criam caixas de seleção. Em Issues e Pull Requests do GitHub, elas são **interativas** — você pode marcar e desmarcar diretamente na página e o GitHub exibe o progresso automaticamente (ex.: *2 of 4 tasks*).

```markdown
- [x] Criar a branch
- [x] Escrever o artigo
- [ ] Abrir o Pull Request
- [ ] Receber aprovação no Code Review
```

Resultado:

- [x] Criar a branch
- [x] Escrever o artigo
- [ ] Abrir o Pull Request
- [ ] Receber aprovação no Code Review

---

## 5. Blocos de Código com Realce de Sintaxe

Envolva o código com três crases (`` ``` ``) e informe a linguagem logo após a abertura para ativar o destaque de cores (*syntax highlighting*):

````markdown
```python
def saudacao(nome: str) -> str:
    return f"Olá, {nome}!"
```
````

Resultado:

```python
def saudacao(nome: str) -> str:
    return f"Olá, {nome}!"
```

Linguagens mais usadas no dia a dia: `bash`, `python`, `javascript`, `typescript`, `json`, `yaml`, `sql`, `markdown`, `diff`.

> [!NOTE]
> Para exibir um bloco de código Markdown **dentro** de outro bloco de código, use **quatro crases** (`` ```` ``) por fora e **três crases** (`` ``` ``) por dentro.

---

## 6. Alertas Visuais Nativos do GitHub

O GFM suporta cinco alertas nativos com ícones e cores padronizadas. Basta iniciar um blockquote com o marcador entre colchetes:

```markdown
> [!NOTE]
> Informação complementar útil que vale destacar para o leitor.

> [!TIP]
> Sugestão prática para fazer algo de forma melhor ou mais rápida.

> [!IMPORTANT]
> Informação essencial que o leitor não pode ignorar.

> [!WARNING]
> Atenção redobrada: risco ou comportamento que exige cuidado.

> [!CAUTION]
> Alerta crítico sobre ações com consequências negativas ou irreversíveis.
```

Veja como os cinco alertas são renderizados no GitHub:

> [!NOTE]
> Informação complementar útil que vale destacar para o leitor.

> [!TIP]
> Sugestão prática para fazer algo de forma melhor ou mais rápida.

> [!IMPORTANT]
> Informação essencial que o leitor não pode ignorar.

> [!WARNING]
> Atenção redobrada: risco ou comportamento que exige cuidado.

> [!CAUTION]
> Alerta crítico sobre ações com consequências negativas ou irreversíveis.

> [!TIP]
> Use alertas com moderação. Se toda a página estiver em destaque, nada realmente chama atenção.

---

## 7. Recursos Extras do GFM

| Recurso | Como escrever | O que faz |
| :--- | :--- | :--- |
| **Menção** | `@usuario` | Notifica a pessoa ou equipe |
| **Referência a Issue/PR** | `#12` | Cria link direto para a Issue ou Pull Request |
| **Fechar Issue** | `Closes #12` | Fecha a Issue automaticamente quando o PR é mesclado |
| **Diagrama Mermaid** | Bloco `` ```mermaid `` | Renderiza fluxogramas, diagramas de sequência e `gitGraph` |
| **Seção recolhível** | `<details><summary>...</summary>...</details>` | Esconde logs longos ou respostas de exercícios |

---

## 8. Exemplo Prático de Descrição de Pull Request

Abaixo está um exemplo completo combinando vários recursos de GFM em um Pull Request real:

````markdown
## O que foi feito

Adiciona o artigo sobre Code Review em `conceitos/05-code-review.md` com fluxograma Mermaid e exemplos práticos.

## Checklist

- [x] Segui o padrão de Conventional Commits
- [x] Conteúdo revisado em PT-BR
- [ ] Revisão de um colega da equipe

> [!NOTE]
> O diagrama do ciclo de revisão foi escrito em Mermaid para facilitar a manutenção.

Closes #12
````

---

## ✅ Checklist de Revisão

- [ ] Sei estruturar documentos com hierarquia correta de títulos (`#`, `##`, `###`) sem pular níveis.
- [ ] Sei formatar tabelas, listas de tarefas (`- [x]` / `- [ ]`) e blocos de código com realce de sintaxe.
- [ ] Conheço os 5 alertas nativos do GFM (`NOTE`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION`).
- [ ] Sei usar `<details>` para ocultar conteúdos extensos e blocos `mermaid` para diagramas.
- [ ] Consigo escrever descrições claras e bem formatadas em READMEs, Issues e Pull Requests.

---

## 📚 Referências

- [GitHub Docs: Sintaxe básica de escrita e formatação](https://docs.github.com/pt/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [GitHub Docs: Sobre listas de tarefas](https://docs.github.com/pt/get-started/writing-on-github/working-with-advanced-formatting/about-task-lists)
- [GitHub Docs: Criando e destacando blocos de código](https://docs.github.com/pt/get-started/writing-on-github/working-with-advanced-formatting/creating-and-highlighting-code-blocks)
- [GitHub Docs: Criando diagramas com Mermaid](https://docs.github.com/pt/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- [GitHub Flavored Markdown Spec](https://github.github.com/gfm/)

---

[⬅️ Anterior: 06. Estratégias de Versionamento](06-estrategias-versionamento.md) | [📚 Índice](./README.md) | [Próximo: Recursos do GitHub ➡️](../recursos/README.md)
