# 08. O Arquivo .gitignore

> 📍 **Trilha:** [Módulo 04](../../README.md) › [Git](../README.md) › [Conceitos](./README.md)

Nem tudo o que existe na pasta do seu projeto deve ir para o repositório. Arquivos com senhas, dependências gigantescas que podem ser reinstaladas e arquivos temporários do sistema operacional poluem o histórico e colocam a segurança do projeto em risco.

O **`.gitignore`** é um arquivo de texto (geralmente na raiz do repositório) que lista padrões de arquivos e pastas que o Git deve ignorar. Arquivos ignorados não aparecem como *Untracked* no `git status` e não entram em um `git add .`. Como o próprio `.gitignore` é versionado, as regras valem para toda a equipe.

```mermaid
flowchart TD
    A["Arquivo novo na pasta do projeto"] --> B{"Algum padrão do .gitignore combina?"}
    B -->|Sim| C["Ignorado (fora do git status e do git add)"]
    B -->|Não| D["Untracked (aparece no git status)"]
    D -->|"git add"| E["Staged"]
    E -->|"git commit"| F["Tracked (o Git já acompanha o arquivo)"]
    F --> G["Adicionar ao .gitignore agora não desrastreia"]
    G -->|"git rm --cached"| C
```

---

## 1. O Que Deve Ser Ignorado (e Por Quê)

| Categoria | Por que ignorar | Exemplos |
| :--- | :--- | :--- |
| **Senhas e credenciais** | Repositórios são clonados e frequentemente públicos; robôs varrem o GitHub buscando chaves expostas em segundos | `.env`, `*.pem`, `*.key`, `secrets.json` |
| **Diretórios de dependências** | Ocupam centenas de megabytes e podem ser recriados com um comando | `node_modules/`, `venv/`, `.venv/`, `vendor/` |
| **Arquivos compilados e cache** | São gerados automaticamente a partir do código-fonte | `dist/`, `build/`, `*.pyc`, `__pycache__/` |
| **Arquivos de IDE e sistema** | Preferências pessoais geram ruído e conflitos desnecessários na equipe | `.idea/`, `.vscode/`, `.DS_Store`, `Thumbs.db` |

> [!TIP]
> **Boa prática:** versione um arquivo `.env.example` contendo apenas os **nomes** das variáveis (sem valores reais) e mantenha o `.env` fora do Git. O mesmo vale para dependências: versione o manifesto (`package.json`, `requirements.txt`), nunca a pasta `node_modules/` ou `venv/`.

---

## 2. Sintaxe de Padrões Glob

O `.gitignore` é avaliado linha por linha:

| Padrão | Significado | Exemplo |
| :--- | :--- | :--- |
| `#` | Comentário | `# Dependências` |
| `*` | Qualquer sequência de caracteres, exceto `/` | `*.log` ignora `erro.log` e `acesso.log` |
| `?` | Exatamente um caractere | `foto?.jpg` ignora `foto1.jpg`, mas não `foto10.jpg` |
| `**` | Qualquer quantidade de subpastas | `**/logs` ignora `logs/` em qualquer nível |
| `nome/` | Barra no final: aplica-se apenas a diretórios | `logs/` ignora a pasta e todo o conteúdo dela |
| `/nome` | Barra no início: aplica-se apenas na raiz do projeto | `/build` ignora `build/` na raiz, mas não `src/build/` |
| `!` | Negação: volta a incluir um arquivo que foi ignorado | `*.log` seguido de `!importante.log` |

### Exemplo de `.gitignore` Completo

```gitignore
# Dependências
node_modules/
venv/

# Segredos (mantém o exemplo versionado)
.env
!.env.example

# Build
dist/
build/

# IDE e sistema operacional
.idea/
.DS_Store

# Logs (mantém o log importante)
*.log
!importante.log
```

### Cuidado com a Negação (`!`)

Não é possível reincluir um arquivo se a **pasta pai** inteira foi ignorada, porque o Git nem chega a entrar nela. Nesse caso, ignore o *conteúdo* da pasta (`logs/*`) em vez da pasta (`logs/`):

```gitignore
# Não funciona: o Git não entra em logs/
logs/
!logs/importante.log

# Funciona: ignora os arquivos internos e abre exceção para um deles
logs/*
!logs/importante.log
```

> [!TIP]
> Quando um arquivo não estiver sendo ignorado como esperado, rode `git check-ignore -v caminho/do/arquivo`. O Git mostra exatamente qual arquivo e qual linha estão aplicando a regra.

---

## 3. Onde Mais Ignorar Arquivos e Templates Prontos

Além do `.gitignore` na raiz do repositório, o Git oferece mais dois locais muito úteis:

| Arquivo | Escopo | Quando usar |
| :--- | :--- | :--- |
| **`.gitignore`** (no projeto) | Compartilhado com toda a equipe (versionado) | Regras do projeto (`node_modules/`, `.env`, `dist/`). |
| **`.git/info/exclude`** | Apenas na sua cópia local de **um** repositório (não versionado) | Arquivos temporários pessoais naquele projeto (ex.: suas anotações `rascunho.md`). |
| **`.gitignore` global** (`core.excludesFile`) | Todos os repositórios da **sua máquina** (não versionado) | Lixo do seu SO ou IDE (`.DS_Store`, `Thumbs.db`, `.vscode/`). |

Para configurar um `.gitignore` global na sua máquina:

```bash
git config --global core.excludesFile ~/.gitignore_global
```

### Não Precisa Escrever do Zero: Use Templates!

Para não esquecer nada em projetos Python, Node.js, Java, Go ou AWS, use templates mantidos pela comunidade:

- **[gitignore.io (Toptal)](https://www.toptal.com/developers/gitignore):** gera um `.gitignore` pronto combinando linguagem, framework, IDE e sistema operacional.
- **[github/gitignore](https://github.com/github/gitignore):** coleção oficial de templates do GitHub (usada automaticamente quando você cria um repositório novo pela interface web).

---

## 4. Correção de Incidentes: Quando um Arquivo Já Foi Commitado

### 4.1 O Problema

O `.gitignore` **só funciona para arquivos ainda não rastreados (*Untracked*)**. Se você já commitou o `.env` ou a pasta `node_modules/` por engano, apenas adicionar o nome ao `.gitignore` não resolve: o Git continuará rastreando o arquivo.

### 4.2 A Solução: `git rm --cached`

O comando `git rm --cached` remove o arquivo do índice do Git (deixando de rastreá-lo), **sem apagá-lo do seu disco**:

```bash
# 1. Adicionar a regra no .gitignore
echo ".env" >> .gitignore

# 2. Desrastrear o arquivo mantendo-o no disco
git rm --cached .env

# 3. Registrar a correção no histórico
git add .gitignore
git commit -m "chore: remove .env do versionamento e adiciona ao .gitignore"
```

Para pastas inteiras, adicione a flag recursiva `-r`:

```bash
git rm -r --cached node_modules/
```

> [!WARNING]
> Sem a flag `--cached`, o comando `git rm` apaga o arquivo **também da sua pasta de trabalho**.

### 4.3 E o Histórico Antigo?

> [!CAUTION]
> O `git rm --cached` remove o arquivo dos commits **futuros**, mas as versões antigas continuam acessíveis no histórico do Git.

Se você commitou uma **senha, token ou chave de API** real por engano, siga esta ordem:

1. **Revogue e gire (troque) a credencial imediatamente** — considere-a comprometida no instante em que saiu da sua máquina.
2. Desrastreie o arquivo com `git rm --cached` e adicione-o ao `.gitignore`.
3. Se precisar apagar o arquivo de todo o histórico do repositório (por exemplo, para remover um binário gigante ou limpar rastros após revogar a chave), utilize a ferramenta oficial recomendada **`git filter-repo`** (que substitui o antigo `git filter-branch`) para reescrever o histórico com segurança.

---

## ✅ Checklist de Revisão

- [ ] Sei quais categorias de arquivos nunca devem ser versionadas (segredos, dependências, builds e arquivos pessoais de IDE/SO).
- [ ] Entendo os padrões glob essenciais (`*`, `**`, `/`, `!`) e sei depurar regras com `git check-ignore -v`.
- [ ] Conheço a diferença entre `.gitignore` do projeto, `.git/info/exclude` e `.gitignore` global (`core.excludesFile`).
- [ ] Sei desrastrear um arquivo commitado por engano usando `git rm --cached` e sei que credenciais vazadas precisam ser revogadas imediatamente.

---

## 📚 Referências

- [Pro Git Book (PT-BR) — Ignorando Arquivos](https://git-scm.com/book/pt-br/v2/Fundamentos-de-Git-Gravando-Altera%C3%A7%C3%B5es-em-Seu-Reposit%C3%B3rio#_ignoring)
- [Documentação Oficial — `gitignore`](https://git-scm.com/docs/gitignore)
- [GitHub — Coleção Oficial de Templates `.gitignore`](https://github.com/github/gitignore)
- [Ferramenta `git-filter-repo` (limpeza de histórico)](https://github.com/newren/git-filter-repo)

---

[⬅️ Anterior: 07. Estratégias de Integração: Merge vs. Rebase](./07-estrategias-de-integracao-merge-vs-rebase.md) | [📚 Índice de Conceitos](./README.md) | [Próximo: Comandos do Git ➡️](../comandos/README.md)
