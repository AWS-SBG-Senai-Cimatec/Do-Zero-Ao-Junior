# 04. Configuração, Rastreabilidade e Identidade

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Conceitos](./README.md)

Antes de registrar o primeiro *commit* em qualquer projeto, é fundamental configurar a sua **identidade de desenvolvedor** no Git. Cada alteração gravada no histórico carrega metadados informando quem escreveu o código e quem o aplicou.

Uma configuração correta evita problemas de auditoria, garante a atribuição justa das suas contribuições (como os quadradinhos verdes no perfil do GitHub) e protege sua privacidade contra o vazamento acidental de dados pessoais ou corporativos.

---

## 🎛️ Escopos de Configuração e Precedência

O Git permite definir configurações em três níveis diferentes de escopo. Entender essa hierarquia ajuda a aplicar regras globais sem interferir em projetos específicos:

```mermaid
flowchart LR
    S["1. System (/etc/gitconfig)"] -->|"sobrescrito por"| G["2. Global (~/.gitconfig)"]
    G -->|"sobrescrito por"| L["3. Local (.git/config)"]
```

### 1. Sistema (`--system`)
- **Abrangência:** aplica-se a **todos os usuários e repositórios** da máquina.
- **Onde fica salvo:** no arquivo `/etc/gitconfig` (exige privilégios de administrador/root).
- **Uso típico:** padrões definidos por equipes de TI em computadores corporativos.

### 2. Global (`--global`)
- **Abrangência:** aplica-se a **todos os repositórios do seu usuário atual** no computador.
- **Onde fica salvo:** no diretório do seu usuário (`C:\Users\<SeuUsuario>\.gitconfig` no Windows ou `~/.gitconfig` no Linux/macOS).
- **Uso típico:** nome padrão, e-mail principal, branch inicial, editor de texto e quebras de linha.

### 3. Local (`--local`)
- **Abrangência:** aplica-se **exclusivamente ao repositório atual** onde o comando é executado.
- **Onde fica salvo:** no arquivo oculto `.git/config` dentro da pasta do projeto.
- **Uso típico:** sobrescrever o e-mail global para usar o e-mail corporativo em um projeto da empresa.

| Escopo | Opção do Comando | Local de Armazenamento | Nível de Prioridade |
| :--- | :--- | :--- | :--- |
| **Local** | `git config --local` | `.git/config` (dentro do projeto) | 🟢 **Mais alta** (sobrescreve os outros) |
| **Global** | `git config --global` | `~/.gitconfig` (pasta do usuário) | 🟡 **Média** |
| **System** | `git config --system` | `/etc/gitconfig` (raiz do sistema) | 🔴 **Mais baixa** |

> [!TIP]
> **Regra de precedência:** a configuração mais específica sempre vence. Se você definiu um e-mail `--global` como `nome@pessoal.com`, mas no repositório da empresa definiu `--local` como `nome@empresa.com`, o Git usará o e-mail da empresa nos commits daquele projeto.

---

## 👤 Configurações Essenciais do Desenvolvedor

Para deixar o ambiente pronto, configure os parâmetros abaixo no terminal:

### 1. Definir Nome e E-mail de Autor

```bash
git config --global user.name "Seu Nome Completo"
git config --global user.email "seu.email@exemplo.com"
```

### 2. Definir o Nome da Branch Padrão

Por convenção atual da indústria, novos repositórios devem iniciar com a branch principal chamada `main`:

```bash
git config --global init.defaultBranch main
```

> [!NOTE]
> Uma *branch* (ramificação) é uma linha do tempo independente de desenvolvimento. Vamos explorá-las em detalhes em [06. Branches e Ponteiros (HEAD)](./06-branches-e-ponteiros-head.md).

### 3. Configurar o Editor de Texto Padrão

Quando o Git precisar que você escreva uma mensagem longa de commit ou edite um rebase interativo, ele abrirá o editor configurado. O comando `code --wait` configura especificamente o **Visual Studio Code** (a flag `--wait` faz o Git esperar você fechar a aba antes de continuar), mas você pode escolher o editor que preferir:

```bash
# Visual Studio Code (VS Code)
git config --global core.editor "code --wait"

# Alternativas comuns no terminal
git config --global core.editor "nano"
git config --global core.editor "vim"
```

### 4. Padronizar Quebras de Linha (`core.autocrlf`)

Windows usa `CRLF` (`\r\n`) para quebrar linhas, enquanto Linux e macOS usam `LF` (`\n`). Sem essa configuração, um arquivo editado em outro sistema operacional pode aparecer no `git diff` como se **todas as linhas** tivessem sido alteradas.

```bash
# No Windows: converte para LF ao commitar e para CRLF ao baixar
git config --global core.autocrlf true

# No Linux ou macOS: garante LF ao commitar sem mexer no checkout
git config --global core.autocrlf input
```

### 5. Inspecionar as Configurações Ativas

```bash
# Lista todas as configurações e o arquivo de origem de cada uma
git config --list --show-origin

# Consulta o valor efetivo de uma chave específica
git config user.email
```

---

## 🔀 Múltiplas Identidades Automáticas com `includeIf`

Se você trabalha com projetos **pessoais** e projetos da **empresa** na mesma máquina, configurar `--local` manualmente em cada repositório novo é fácil de esquecer. O recurso `includeIf` resolve isso automaticamente com base na pasta onde o projeto está salvo!

No seu arquivo `~/.gitconfig`:

```ini
[user]
    name = Maria Silva
    email = maria@pessoal.com

[includeIf "gitdir:~/trabalho/"]
    path = ~/.gitconfig-trabalho
```

E no arquivo `~/.gitconfig-trabalho`:

```ini
[user]
    email = maria.silva@empresa.com
```

A partir daí, qualquer repositório clonado ou criado dentro de `~/trabalho/` usará automaticamente o e-mail corporativo, enquanto o restante da máquina continua com o e-mail pessoal.

---

## 🔒 Rastreabilidade e Segurança

### Author vs. Committer: Qual é a diferença?

O Git distingue quem escreveu a alteração de quem a aplicou no repositório:

- **Author (Autor):** a pessoa que originalmente escreveu o código e criou a alteração (`user.name` e `user.email`).
- **Committer (Comitente):** a pessoa (ou sistema) que aplicou o commit no histórico. O *Committer* pode ser diferente do *Author* quando um commit passa por `rebase`, `cherry-pick`, `amend` por outra pessoa ou é integrado pela interface web do GitHub.

### Privacidade de E-mail em Repositórios Públicos

> [!WARNING]
> Todo commit enviado para um repositório público no GitHub expõe o e-mail configurado no `user.email` no histórico aberto para qualquer pessoa (e robôs de spam).

Para proteger seu e-mail pessoal em projetos públicos, acesse **Settings › Emails** no GitHub e ative **"Keep my email addresses private"**. O GitHub fornecerá um endereço anônimo no formato `ID+username@users.noreply.github.com` que continua contabilizando suas contribuições normalmente:

```bash
git config --global user.email "12345678+seu-usuario@users.noreply.github.com"
```

---

## ✅ Checklist de Revisão

- [ ] Entendo a ordem de precedência entre `--system`, `--global` e `--local`.
- [ ] Configurei `user.name`, `user.email`, `init.defaultBranch`, `core.editor` e `core.autocrlf` na minha máquina.
- [ ] Sei como usar `includeIf` para separar automaticamente minha identidade pessoal da corporativa.
- [ ] Entendo a diferença entre **Author** e **Committer** e como usar o e-mail `noreply` do GitHub para proteger minha privacidade.

---

## 📚 Referências

- [Pro Git Book (PT-BR) — Configuração Inicial do Git](https://git-scm.com/book/pt-br/v2/Come%C3%A7ando-Configura%C3%A7%C3%A3o-Inicial-do-Git)
- [Documentação Oficial — `git config` (incluindo `includeIf`)](https://git-scm.com/docs/git-config)
- [GitHub Docs — Configurando seu e-mail de commit](https://docs.github.com/pt/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/setting-your-commit-email-address)

---

[⬅️ Anterior: 03. Zonas e Ciclo de Vida de Arquivos](./03-zonas-e-ciclo-de-vida-de-arquivos.md) | [📚 Índice de Conceitos](./README.md) | [Próximo: 05. Anatomia de um Commit e Conventional Commits ➡️](./05-anatomia-de-um-commit-e-conventional-commits.md)
