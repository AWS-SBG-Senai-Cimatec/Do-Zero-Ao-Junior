# Guia 01: Configurando uma Chave SSH do Zero

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Guias Práticos](./README.md)

## 🎯 Cenário, Objetivos e Pré-requisitos

### Cenário

Você acabou de instalar o Git e quer clonar e enviar código para o GitHub sem precisar informar credenciais ou tokens a cada `git push`. A forma mais prática e segura no dia a dia de uma pessoa desenvolvedora é autenticar usando **chaves SSH**.

### Objetivos

Ao final deste guia, você será capaz de:

- Entender o que é SSH e como funciona o par de chaves pública e privada.
- Gerar um par de chaves SSH moderno (Ed25519) no seu computador.
- Iniciar o `ssh-agent` e carregar sua chave no Linux, Windows (PowerShell/Git Bash) ou macOS.
- Cadastrar a chave pública na sua conta do GitHub e testar a conexão.
- Clonar repositórios via SSH e migrar repositórios já clonados via HTTPS para SSH.

### Pré-requisitos

- Uma conta ativa no [GitHub](https://github.com/).
- O Git instalado e configurado ([Configuração, rastreabilidade e identidade](../../git/conceitos/04-configuracao-rastreabilidade-e-identidade.md)).
- Acesso a um terminal (Git Bash, PowerShell, terminal do Linux ou macOS).
- Conexão com a internet.

Para confirmar que o Git está instalado, execute:

```bash
git --version
```

Se o comando retornar uma versão (por exemplo, `git version 2.47.0`), você está pronto(a) para começar.

---

## 🗺️ Visão Geral do Fluxo

**SSH** (*Secure Shell*) é um protocolo que estabelece uma conexão criptografada entre o seu computador e um servidor remoto. No GitHub, ele autentica operações como `clone`, `fetch`, `pull` e `push` usando um par de chaves criptográficas:

- **Chave privada (`id_ed25519`):** fica guardada exclusivamente no seu computador e **nunca** deve ser compartilhada.
- **Chave pública (`id_ed25519.pub`):** é cadastrada na sua conta do GitHub.

Imagine que a **chave pública** funciona como um **cadeado** que você entrega ao GitHub, enquanto a **chave privada** é a **chave** que fica guardada com você. Quando você executa um `git push`, o GitHub usa o cadeado para desafiar o seu computador; sua máquina prova que possui a chave correspondente sem nunca precisar enviá-la pela rede.

```mermaid
sequenceDiagram
    participant PC as Seu Computador (Chave Privada)
    participant GH as GitHub (Chave Pública)
    PC->>GH: 1. Solicita conexão (git push / ssh -T)
    GH->>PC: 2. Envia desafio criptográfico usando a chave pública
    PC->>PC: 3. Assina o desafio localmente com a chave privada
    PC->>GH: 4. Retorna a assinatura (chave privada nunca sai do PC)
    GH->>PC: 5. Valida assinatura e libera a operação Git
```

> [!CAUTION]
> Nunca compartilhe, envie por chat ou faça commit da sua **chave privada** (`id_ed25519`). Apenas o arquivo terminado em `.pub` deve ser cadastrado no GitHub.

---

## 🛠️ Passo a Passo Prático

### 1. Verifique se já existem chaves SSH

Antes de gerar uma nova chave, confira se o seu computador já possui alguma no diretório `.ssh`.

**No Linux, macOS ou Git Bash:**

```bash
ls -al ~/.ssh
```

**No Windows PowerShell:**

```powershell
Get-ChildItem "$HOME\.ssh"
```

Procure por pares de arquivos como:

- `id_ed25519` (chave privada) e `id_ed25519.pub` (chave pública).
- `id_rsa` e `id_rsa.pub` (algoritmo mais antigo).

Se já existir uma chave sua nesse computador e você souber a *passphrase* dela, pode pular para o passo 3. Caso o diretório não exista ou esteja vazio, siga para o próximo passo.

---

### 2. Gere um novo par de chaves SSH

O algoritmo recomendado pelo GitHub é o **Ed25519**, por ser mais seguro e compacto. Execute o comando abaixo substituindo pelo e-mail da sua conta no GitHub:

```bash
ssh-keygen -t ed25519 -C "seu-email@example.com"
```

O terminal fará duas perguntas:

```console
Generating public/private ed25519 key pair.
Enter file in which to save the key (/home/usuario/.ssh/id_ed25519):
```

1. **Local do arquivo:** pressione `Enter` para aceitar o caminho padrão (`~/.ssh/id_ed25519`).
2. **Passphrase:** digite uma senha extra para proteger a chave privada caso alguém tenha acesso ao seu computador (ou pressione `Enter` duas vezes se preferir sem passphrase). Ao digitar, os caracteres não aparecem no terminal — isso é normal.

Ao finalizar, dois arquivos serão criados:

```text
~/.ssh/id_ed25519       # Chave privada (SECRETA)
~/.ssh/id_ed25519.pub   # Chave pública (vai para o GitHub)
```

---

### 3. Inicie o `ssh-agent` e adicione a chave privada

O `ssh-agent` mantém sua chave carregada em memória para que você não precise digitar a *passphrase* a cada comando Git. Siga as instruções do seu sistema operacional:

#### Linux ou Git Bash (Windows)

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

#### Windows PowerShell

No Windows, o serviço nativo `ssh-agent` do OpenSSH costuma vir desabilitado por padrão. Abra o PowerShell **como Administrador** na primeira vez para habilitá-lo:

```powershell
# Verifica o status atual do serviço
Get-Service ssh-agent

# Configura para iniciar automaticamente e inicia o serviço
Set-Service -Name ssh-agent -StartupType Automatic
Start-Service ssh-agent
```

Depois, em um terminal PowerShell normal, adicione a chave privada:

```powershell
ssh-add "$HOME\.ssh\id_ed25519"
```

#### macOS

Inicie o agente em segundo plano:

```bash
eval "$(ssh-agent -s)"
```

Para que o macOS lembre automaticamente sua chave e armazene a *passphrase* no Keychain, crie ou edite o arquivo `~/.ssh/config` com o conteúdo abaixo:

```text
Host github.com
  AddKeysToAgent yes
  UseKeychain yes
  IdentityFile ~/.ssh/id_ed25519
```

Em seguida, adicione a chave privada ao agente e ao Keychain:

```bash
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```

---

### 4. Copie a chave pública

Copie o conteúdo completo do arquivo `.pub` para a área de transferência:

**Linux ou Git Bash (exibir no terminal para copiar):**

```bash
cat ~/.ssh/id_ed25519.pub
```

> [!TIP]
> No **Git Bash (Windows)** você pode copiar direto para a área de transferência com `clip < ~/.ssh/id_ed25519.pub`.

**Windows PowerShell (copiar direto para a área de transferência):**

```powershell
Get-Content "$HOME\.ssh\id_ed25519.pub" | Set-Clipboard
```

**macOS (copiar direto para a área de transferência):**

```bash
pbcopy < ~/.ssh/id_ed25519.pub
```

O conteúdo copiado será uma única linha começando com `ssh-ed25519` e terminando com o seu e-mail.

---

### 5. Cadastre a chave pública no GitHub

1. Acesse o [GitHub](https://github.com/) e clique na sua foto de perfil (canto superior direito).
2. Abra **Settings**.
3. No menu lateral, clique em **SSH and GPG keys**.
4. Clique em **New SSH key**.
5. Em **Title**, dê um nome que identifique a máquina (ex.: `Notebook pessoal` ou `PC trabalho`).
6. Em **Key type**, mantenha **Authentication Key**.
7. Em **Key**, cole o conteúdo copiado do arquivo `id_ed25519.pub`.
8. Clique em **Add SSH key** e confirme sua senha ou autenticação de dois fatores (2FA), se solicitado.

---

### 6. Teste a conexão com o GitHub

No terminal, execute:

```bash
ssh -T git@github.com
```

Na primeira conexão, o SSH perguntará se você confia no servidor `github.com`. Confira a impressão digital (*fingerprint*) exibida com a lista oficial em [GitHub Docs — Impressões digitais das chaves SSH do GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints). Se corresponder, digite `yes` e pressione `Enter`.

Uma autenticação bem-sucedida exibe:

```console
Hi SEU-USUARIO! You've successfully authenticated, but GitHub does not provide shell access.
```

> [!NOTE]
> A frase `GitHub does not provide shell access` é completamente normal e esperada! O GitHub permite comandos Git autenticados via SSH, mas não abre um terminal interativo no servidor.

---

### 7. Use a URL SSH (e migre repositórios HTTPS existentes)

#### Clonando um repositório novo via SSH

1. Na página do repositório no GitHub, clique no botão verde **Code**.
2. Selecione a aba **SSH** e copie a URL no formato `git@github.com:USUARIO/REPOSITORIO.git`.
3. Execute no terminal:

```bash
git clone git@github.com:USUARIO/REPOSITORIO.git
```

#### Migrando um repositório já clonado via HTTPS para SSH

Se você já tem um repositório clonado usando `https://github.com/...`, não precisa cloná-lo novamente! Basta atualizar a URL do remoto `origin`:

```bash
# 1. Verifique a URL atual (provavelmente https://...)
git remote -v

# 2. Altere o remoto origin para a URL SSH
git remote set-url origin git@github.com:USUARIO/REPOSITORIO.git

# 3. Confirme a alteração
git remote -v
```

> [!IMPORTANT]
> Ter uma chave SSH autenticada comprova **quem você é**, mas não concede automaticamente permissão de escrita em qualquer repositório. Para fazer `push`, sua conta precisa ter permissão de colaborador ou enviar alterações para um fork próprio.

---

## 🧯 Resolução de Problemas Comuns

| Problema | Causa Provável | Como Resolver |
| --- | --- | --- |
| `Permission denied (publickey)` | Chave pública não cadastrada na conta certa ou chave privada não carregada no `ssh-agent`. | Rode `ssh-add -l` para ver se a chave está carregada. Se estiver vazia, execute `ssh-add ~/.ssh/id_ed25519` e confirme no GitHub se a `.pub` está cadastrada. |
| `Could not open a connection to your authentication agent` | O serviço `ssh-agent` não foi iniciado no terminal atual. | No Linux/Git Bash rode `eval "$(ssh-agent -s)"`. No PowerShell rode `Start-Service ssh-agent` (como Admin na primeira vez). |
| `ssh -T` funciona, mas `git push` pede senha ou falha | O repositório ainda está usando URL HTTPS ou você não tem permissão de escrita. | Confira `git remote -v`. Se mostrar `https://`, migre com `git remote set-url origin git@github.com:USUARIO/REPOSITORIO.git`. |
| Cadastrei a chave na conta errada | Você estava logado(a) em outra conta GitHub ao adicionar a chave. | Remova a chave em **Settings → SSH and GPG keys** na conta incorreta e cadastre o conteúdo de `id_ed25519.pub` na conta desejada. |
| Erro `WARNING: UNPROTECTED PRIVATE KEY FILE!` | Permissões muito abertas no arquivo da chave privada (Linux/macOS). | Restrinja as permissões com `chmod 600 ~/.ssh/id_ed25519`. |

---

## ✅ Checklist de Conclusão

- [ ] Verifiquei se já existia uma chave SSH adequada no meu computador.
- [ ] Gerei um par de chaves Ed25519 e mantive a chave privada (`id_ed25519`) protegida.
- [ ] Iniciei o `ssh-agent` e adicionei minha chave privada.
- [ ] Cadastrei a chave pública (`id_ed25519.pub`) na minha conta do GitHub.
- [ ] Testei a autenticação com `ssh -T git@github.com` e recebi a mensagem de sucesso.
- [ ] Sei clonar repositórios via SSH e migrar um remoto HTTPS existente com `git remote set-url`.

---

## 📚 Referências

- [GitHub Docs — Conectar-se ao GitHub com SSH](https://docs.github.com/pt/authentication/connecting-to-github-with-ssh)
- [GitHub Docs — Gerar uma nova chave SSH e adicioná-la ao agente SSH](https://docs.github.com/pt/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)
- [GitHub Docs — Adicionar uma nova chave SSH à sua conta do GitHub](https://docs.github.com/pt/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)
- [GitHub Docs — Testar sua conexão SSH](https://docs.github.com/pt/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection)
- [GitHub Docs — Impressões digitais das chaves SSH do GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints)

---

[⬅️ Anterior: Índice de Guias](./README.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 02 — Contribuindo em Open Source ➡️](./guia-02-contribuindo-em-projeto-open-source-fork-e-pr.md)
