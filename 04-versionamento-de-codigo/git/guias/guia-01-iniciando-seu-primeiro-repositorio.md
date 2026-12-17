# Guia 01: Iniciando seu Primeiro Repositório Git

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Guias Práticos](./README.md)

Imagine que você está começando a construir uma casa. Antes de erguer as paredes, você precisa preparar o terreno e organizar a caixa de ferramentas, certo? É exatamente isso que faremos aqui!

Neste guia prático você dará o primeiro passo fundamental na vida de qualquer pessoa que escreve código: **transformar uma pasta comum do seu computador em um repositório versionado pelo Git**, com identidade configurada, arquivos essenciais e o primeiro commit registrado de forma profissional.

---

## 🎬 Cenário, Objetivos e Pré-requisitos

**Cenário:** Você vai iniciar um novo projeto no seu computador (pode ser um site, uma API ou um script de automação). No momento, ele ainda não existe ou é apenas uma pasta comum do sistema operacional. Seu objetivo é dar "superpoderes" a essa pasta ativando o rastreamento do Git.

**Ao final deste guia, você será capaz de:**
- Inicializar um repositório Git já usando a branch padrão `main`.
- Conferir e configurar seu nome e e-mail de autoria de commits.
- Criar um `README.md` e um `.gitignore` antes do primeiro commit.
- Entender o fluxo entre **Working Directory**, **Staging Area** e **Repositório Local**.
- Registrar seu primeiro commit seguindo o padrão *Conventional Commits* e conferir o histórico.

**Pré-requisitos:**
- Git instalado (`git --version`).
- Leituras recomendadas de apoio:
  - [Zonas e Ciclo de Vida de Arquivos](../conceitos/03-zonas-e-ciclo-de-vida-de-arquivos.md)
  - [Configuração, Rastreabilidade e Identidade](../conceitos/04-configuracao-rastreabilidade-e-identidade.md)
  - [O Arquivo `.gitignore`](../conceitos/08-o-arquivo-gitignore.md)
  - [Comandos do Fluxo Básico](../comandos/fluxo-basico/README.md)

---

## 🗺️ Visão Geral do Fluxo

```mermaid
flowchart LR
    WD["Working Directory (Pasta do projeto)"] -->|"git add ."| ST["Staging Area (Caixa de papelão)"]
    ST -->|"git commit -m ..."| REPO["Repositório Local (Histórico .git)"]
    IGN[".gitignore"] -.->|"Bloqueia arquivos não rastreados"| WD
```

---

## 🚀 Passo a Passo Prático

> [!NOTE]
> Os comandos abaixo funcionam nativamente no **Git Bash (Windows)**, **Linux** e **macOS**. Onde houver diferença importante no **Windows PowerShell**, deixaremos o alerta explícito.

### 1. Criando e entrando na pasta do projeto

Abra o terminal, crie uma pasta dedicada para este laboratório e entre nela:

```bash
mkdir meu-primeiro-projeto
cd meu-primeiro-projeto
```

> [!TIP]
> Se a pasta já existir no seu computador, você pode digitar `cd ` (com espaço no final) e arrastar a pasta do gerenciador de arquivos diretamente para a janela do terminal.

---

### 2. Inicializando o repositório (`git init`)

Agora vamos oficializar a criação do repositório. Para evitar a nomenclatura legada (`master`), já definimos a branch principal como `main`:

```bash
git init -b main
```

**O que acontece nos bastidores?**  
O Git cria uma pasta oculta chamada `.git` dentro de `meu-primeiro-projeto`. É ali que todo o histórico, as ramificações e os metadados do projeto ficam guardados.

---

### 3. Verificando suas credenciais (`git config`)

Antes de registrar qualquer alteração, o Git precisa saber **quem é você**, pois todo commit leva a assinatura de nome e e-mail do autor.

Verifique se já existem credenciais configuradas e, se necessário, defina-as para este repositório:

```bash
# Verifica as configurações atuais
git config user.name
git config user.email

# Se os comandos acima retornarem vazio, configure localmente:
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
```

> [!TIP]
> Para não precisar repetir isso em todos os projetos da sua máquina, você pode adicionar a flag `--global` (ex.: `git config --global user.name "Seu Nome"`).

---

### 4. Criando os arquivos essenciais (`README.md` e `.gitignore`)

Todo repositório profissional nasce com pelo menos dois arquivos fundamentais:

1. **`README.md`**: o cartão de visitas do projeto (explica o que ele faz e como usá-lo).
2. **`.gitignore`**: a "lista de bloqueio" que informa ao Git quais arquivos e pastas devem ser **ignorados** (como credenciais em `.env`, dependências em `node_modules/` e arquivos do sistema).

No **Git Bash, Linux ou macOS**, crie os dois arquivos assim:

```bash
# Cria o README com um título inicial
echo "# Meu Novo Projeto" > README.md

# Cria um .gitignore inicial ignorando dependências e variáveis sensíveis
echo "node_modules/" > .gitignore
echo ".env" >> .gitignore
```

> [!WARNING]
> **Atenção no Windows PowerShell 5.1:** o redirecionamento `echo "..." > .gitignore` cria arquivos em **UTF-16 LE com BOM**, o que pode fazer o Git **não reconhecer as regras do `.gitignore`** corretamente!
>
> Se estiver usando PowerShell 5.1, prefira o **Git Bash** ou use `Set-Content` com UTF-8:
> ```powershell
> Set-Content -Path README.md -Value "# Meu Novo Projeto" -Encoding UTF8
> Set-Content -Path .gitignore -Value @("node_modules/", ".env") -Encoding UTF8
> ```

---

### 5. Inspecionando o estado (`git status`)

O `git status` é o seu **melhor amigo** no dia a dia. Execute-o sempre que quiser saber o que o Git está enxergando na pasta:

```bash
git status
```

Saída esperada:

```console
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        README.md

nothing added to commit but untracked files present (use "git add" to track them)
```

O Git identificou os dois arquivos novos como **não rastreados** (*untracked files*).

---

### 6. Adicionando à Staging Area (`git add`)

Vamos preparar os arquivos para o registro. Pense na **Staging Area** como uma **caixa de papelão** onde você coloca apenas os itens que deseja enviar antes de lacrar a tampa com fita adesiva (o commit):

```bash
git add .
```

O ponto (`.`) instrui o Git a adicionar todas as alterações novas e modificadas do diretório atual (respeitando o que estiver listado no `.gitignore`).

---

### 7. Fazendo o primeiro commit com Conventional Commits

Agora vamos **fechar a caixa com fita adesiva**! Vamos registrar esse estado no histórico usando o padrão **Conventional Commits** (prefixos semânticos como `feat:`, `fix:`, `docs:`, `chore:`):

```bash
git commit -m "chore: inicializa repositorio com README e gitignore"
```

---

### 8. Validando o histórico (`git log --oneline`)

Parabéns! Você acabou de criar seu primeiro commit. Confira o histórico recém-nascido:

```bash
git log --oneline
```

Saída esperada (o hash hexadecimal de 7 caracteres será diferente na sua máquina):

```console
a1b2c3d (HEAD -> main) chore: inicializa repositorio com README e gitignore
```

---

## 🔧 Resolução de Problemas Comuns

| Sintoma | Causa provável | Como resolver |
| :--- | :--- | :--- |
| `Author identity unknown` ao rodar `git commit` | `user.name` ou `user.email` não configurados | Execute `git config user.name "Seu Nome"` e `git config user.email "seu@email.com"` e repita o commit. |
| `unknown switch 'b'` no `git init -b main` | Versão antiga do Git (< 2.28) | Rode `git init` e depois `git checkout -b main` (ou atualize o Git). |
| `.gitignore` parece não estar funcionando no Windows | Arquivo salvo em UTF-16 pelo `echo >` do PowerShell 5.1 | Recrie o arquivo no Git Bash ou com `Set-Content -Encoding UTF8` (ou salve como UTF-8 no VS Code). |
| Arquivo `.env` continuou aparecendo mesmo após adicioná-lo ao `.gitignore` | O arquivo já tinha sido rastreado antes de entrar no `.gitignore` | Remova apenas do rastreamento com `git rm --cached .env` e faça um novo commit. |

---

## 🧠 Desafio de Fixação

**Pergunta:** Suponha que você acabou de criar um arquivo chamado `.env` contendo as senhas do seu banco de dados local. Qual é o momento e a ação correta para garantir que esse arquivo nunca vá parar no histórico do Git?

- [ ] **Opção A:** Fazer o commit primeiro e depois colocar `.env` no arquivo `.gitignore`.
- [ ] **Opção B:** Adicionar a linha `.env` dentro do arquivo `.gitignore` **antes** de executar `git add .`.
- [ ] **Opção C:** Executar `git init` novamente para apagar o histórico de senhas.

<details>
<summary>Ver resposta</summary>

**Resposta correta: Opção B!**

O arquivo `.gitignore` impede que arquivos **ainda não rastreados** entrem na Staging Area e no histórico. Se você fizer `git add` e `git commit` antes de ignorá-lo, o `.env` ficará gravado no histórico de commits mesmo que seja adicionado ao `.gitignore` depois.

</details>

---

## ✅ Checklist de Conclusão

- [ ] Criei a pasta do projeto e inicializei o repositório com `git init -b main`
- [ ] Verifiquei ou configurei minha identidade (`user.name` e `user.email`)
- [ ] Criei os arquivos `README.md` e `.gitignore` em UTF-8
- [ ] Conferi o estado do repositório com `git status`
- [ ] Enviei os arquivos para a Staging Area com `git add .`
- [ ] Realizei o primeiro commit seguindo *Conventional Commits*
- [ ] Confirmei o commit no histórico com `git log --oneline`

---

## 🔗 Referências

- [Documentação oficial do Git — `git-init`](https://git-scm.com/docs/git-init)
- [Documentação oficial do Git — `gitignore`](https://git-scm.com/docs/gitignore)
- [Conventional Commits — Especificação](https://www.conventionalcommits.org/pt-br/)

---

[⬅️ Anterior: Índice de Guias](./README.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 02 — Feature Branches ➡️](./guia-02-fluxo-de-trabalho-com-feature-branches.md)
