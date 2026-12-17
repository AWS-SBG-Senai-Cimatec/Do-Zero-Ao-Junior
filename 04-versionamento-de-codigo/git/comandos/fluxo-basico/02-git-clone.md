# 02. git clone — Clonagem de Repositórios Remotos

> 📍 **Trilha:** [Módulo 04](../../../README.md) › [Git](../../README.md) › [Comandos](../README.md) › [Fluxo Básico](./README.md)

## 🎯 O que faz

O comando `git clone` baixa uma cópia completa de um repositório remoto (como GitHub, GitLab ou Bitbucket) para o seu computador. Ele cria a pasta do projeto, baixa todo o histórico de [commits](./05-git-commit.md), configura automaticamente o endereço remoto chamado `origin` e posiciona você na branch padrão.

> [!NOTE]
> **Na analogia do fotógrafo:** em vez de montar um estúdio do zero, o `git clone` entrega a você uma cópia fiel de um estúdio já pronto, contendo todo o álbum histórico de fotos tiradas até hoje.

---

## 📋 Sintaxe e Flags Essenciais

```bash
git clone [flags] <url-do-repositorio> [<pasta-destino>]
```

| Comando / Flag | Descrição | Quando usar |
| :--- | :--- | :--- |
| `git clone <url>` | Clona o repositório em uma pasta com o mesmo nome do projeto. | Uso padrão no dia a dia. |
| `git clone <url> <pasta>` | Clona o repositório dentro de uma pasta com nome personalizado. | Quando você quer escolher o nome da pasta local. |
| `--depth <n>` | Limita o download aos últimos `n` commits (*shallow clone*). | Em repositórios muito grandes ou pipelines de CI para economizar tempo e disco. |
| `-b <nome>` / `--branch <nome>` | Clona e já posiciona na branch ou tag especificada. | Quando precisa trabalhar diretamente em uma branch diferente da padrão. |
| `--single-branch` | Baixa apenas o histórico da branch informada, ignorando as demais. | Para economizar espaço local em repositórios com muitas branches. |

---

## 💻 Exemplos Práticos e Saída Esperada

### Clonagem via HTTPS vs. SSH

```bash
# Clonagem via HTTPS (mais simples para começar; autentica com token/navegador)
git clone https://github.com/usuario/repositorio.git

# Clonagem via SSH (recomendada para uso frequente após configurar chave SSH)
git clone git@github.com:usuario/repositorio.git

# Clona definindo um nome personalizado para a pasta local
git clone https://github.com/usuario/repositorio.git meu-projeto-local

# Clona baixando apenas o commit mais recente (clone raso)
git clone --depth 1 https://github.com/usuario/repositorio.git

# Clona alternando diretamente para a branch 'desenvolvimento'
git clone --branch desenvolvimento https://github.com/usuario/repositorio.git
```

**Saída esperada no terminal:**

```console
Cloning into 'repositorio'...
remote: Enumerating objects: 42, done.
remote: Counting objects: 100% (42/42), done.
remote: Compressing objects: 30/30, done.
remote: Total 42 (delta 12), reused 38 (delta 8), pack-reused 0
Receiving objects: 100% (42/42), 15.80 KiB | 2.26 MiB/s, done.
Resolving deltas: 100% (12/12), done.
```

O Git conecta ao servidor remoto, baixa os arquivos e objetos compactados, reconstrói o histórico localmente e seleciona a branch padrão para você começar a trabalhar.

---

## 🛡️ Boas Práticas e Cuidados

> [!TIP]
> **HTTPS vs. SSH:** Use **HTTPS** se quiser clonar rapidamente repositórios públicos ou autenticar via GitHub CLI / Credential Manager. Prefira **SSH** no dia a dia profissional para evitar digitar credenciais repetidamente.

> [!IMPORTANT]
> **Verifique o fork antes de clonar:** ao contribuir com repositórios de terceiros ou de equipe, confira se está clonando o seu **fork pessoal** (e não o repositório original onde você não tem permissão de push).

> [!WARNING]
> **Evite repositórios aninhados:** nunca execute `git clone` dentro de uma pasta que já pertence a outro repositório Git. Mantenha cada projeto clonado em sua própria pasta dedicada.

---

## 🔗 Referências e Leituras Relacionadas

- [Documentação oficial: `git-clone` (git-scm.com)](https://git-scm.com/docs/git-clone)
- [Configuração, Rastreabilidade e Identidade](../../conceitos/04-configuracao-rastreabilidade-e-identidade.md)
- [`git remote` — Gerenciamento de Remotos](../sincronizacao/01-git-remote.md)

---

[⬅️ Anterior: 01. git init](./01-git-init.md) | [📚 Índice da Categoria](./README.md) | [Próximo: 03. git status ➡️](./03-git-status.md)
