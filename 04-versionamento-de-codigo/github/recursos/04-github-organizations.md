# 04. GitHub Organizations

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Recursos](./README.md)

Toda pessoa começa no GitHub com uma **conta pessoal**. Porém, quando um grupo, empresa ou comunidade precisa manter vários repositórios com múltiplos responsáveis, a conta pessoal deixa de ser suficiente. É aí que entram as **GitHub Organizations**.

A estrutura de administração do GitHub se organiza em camadas:

```mermaid
flowchart TD
    E["Enterprise<br/>Várias organizações administradas de forma centralizada"] --> O["Organization<br/>Membros, Teams, Repositórios e Políticas"]
    O --> T["Team<br/>Grupo de pessoas com permissões compartilhadas"]
    T --> R["Repositórios e Projects"]
```

---

## 1. O que são GitHub Organizations

Uma **Organization** é uma conta compartilhada que reúne pessoas, equipes (*Teams*), repositórios e projetos sob uma mesma governança. É usada por:

- **Empresas**, para gerenciar código proprietário e equipes de engenharia;
- **Iniciativas acadêmicas e grupos de estudo**, como o AWS Student Builder Group;
- **Comunidades Open Source**, mantidas coletivamente por vários mantenedores.

Ninguém faz login "com a senha da organização": cada pessoa continua usando a própria conta pessoal e recebe um **papel (role)** dentro da organização.

### Papéis dentro de uma Organization

| Papel | O que faz |
| :--- | :--- |
| **Owner** | Controle completo da organização: membros, Teams, políticas de segurança, permissões e faturamento |
| **Member** | Membro padrão, que pode acessar e criar repositórios/Teams conforme as regras da organização |
| **Moderator** | Modera interações da comunidade (bloquear usuários, ocultar comentários abusivos) |
| **Billing manager** | Gerencia apenas cobrança e faturas, sem acesso ao código |
| **Security manager** | Gerencia alertas de segurança e configurações de proteção em toda a organização |
| **Outside collaborator** | Pessoa externa à organização que recebe acesso pontual a repositórios específicos |

> [!IMPORTANT]
> **Boas práticas de continuidade:** mantenha sempre **pelo menos dois Owners** na organização. Assim, a administração nunca fica bloqueada se uma pessoa sair da equipe ou perder acesso à conta.

---

## 2. Conta Pessoal vs. Organization

| Característica | Conta Pessoal | Organization |
| :--- | :--- | :--- |
| **Propriedade dos repositórios** | Pertence à pessoa | Propriedade coletiva da organização |
| **Gestão de acesso** | Um dono convidando colaboradores um a um | Múltiplos Owners, papéis dedicados e Teams |
| **Faturamento** | Individual, vinculado à pessoa | Centralizado (planos Free, Team ou Enterprise) |
| **Permissões em escala** | Configuradas repositório a repositório | Aplicadas a Teams e herdadas em vários repositórios |
| **Se alguém sair do time** | Os repositórios continuam presos à conta pessoal | Os repositórios permanecem intactos na organização |

---

## 3. Equipes (Teams) e Níveis de Acesso

### Teams e `CODEOWNERS`

Uma **Team** agrupa pessoas por área, squad ou função (ex.: `@organizacao/frontend`, `@organizacao/backend`, `@organizacao/seguranca`). Em vez de conceder acesso individualmente em 20 repositórios, você concede acesso à Team inteira de uma vez.

- **Parent e Child Teams:** é possível criar subequipes que herdam automaticamente as permissões da equipe pai.
- **Papéis na Team:** **Member** (integrante) e **Maintainer** (pode gerenciar membros e configurações da equipe).
- **Integração com `CODEOWNERS`:** você pode referenciar uma Team inteira no arquivo `.github/CODEOWNERS` (ex.: `/src/api/ @organizacao/backend`) para que qualquer PR naquela pasta solicite revisão da equipe certa automaticamente.

### Os Cinco Níveis de Permissão em Repositórios

| Permissão | O que permite |
| :--- | :--- |
| **Read** | Visualizar, clonar e comentar em Issues e Pull Requests |
| **Triage** | Gerenciar Issues e PRs (aplicar labels, fechar, atribuir), sem permissão para enviar código |
| **Write** | Enviar alterações e criar branches/PRs — nível padrão para quem desenvolve |
| **Maintain** | Administrar o repositório no dia a dia, sem acesso a ações destrutivas ou configurações críticas |
| **Admin** | Controle total, incluindo regras de segurança, webhooks, transferências e exclusão do repositório |

> [!TIP]
> Quando uma pessoa recebe permissões por mais de uma fonte (diretamente e via Team), prevalece **o maior nível concedido**. Sempre siga o **princípio do menor privilégio**: conceda apenas a permissão necessária para a função.

---

## 4. Segurança e Governança

### Exigência de 2FA (Autenticação em Dois Fatores)

Organizações podem exigir que **todos os membros e colaboradores externos** tenham **2FA (Two-Factor Authentication)** ativado em suas contas pessoais. Essa é uma das medidas mais eficazes contra invasão de contas e comprometimento de código em produção.

### Branch Protection Rules e Repository Rulesets

Para proteger branches críticas como `main` contra alterações diretas ou acidentais, o GitHub oferece dois mecanismos complementares:

- **Branch Protection Rules (modelo clássico):** regras configuradas por padrão de nome de branch no repositório — como exigir Pull Request antes do merge, exigir aprovações mínimas (*required reviews*), exigir *status checks* de CI e bloquear `force push` ou exclusão da branch.
- **Repository Rulesets (evolução moderna):** abordagem mais flexível e recomendada pelo GitHub. Permite:
  - aplicar um mesmo conjunto de regras a **múltiplas branches e tags** (incluindo proteção contra alteração de tags de release);
  - criar regras em nível de **Organization** aplicadas automaticamente a vários repositórios;
  - testar políticas no modo **Evaluate** (observação) antes de bloqueá-las de fato;
  - definir listas de exceção (*bypass list*) granulares por Team ou papel.

> [!NOTE]
> A disponibilidade de alguns recursos avançados de proteção e rulesets em repositórios **privados** depende do plano da conta (GitHub Pro, Team ou Enterprise). Em repositórios públicos, eles estão disponíveis gratuitamente.

---

## ✅ Checklist de Revisão

- [ ] Entendo as diferenças entre uma **conta pessoal** e uma **GitHub Organization**.
- [ ] Conheço os principais papéis da organização (`Owner`, `Member`, `Outside collaborator`, etc.) e por que ter ao menos dois Owners.
- [ ] Sei como **Teams** e **`CODEOWNERS`** simplificam o gerenciamento de acesso e revisões.
- [ ] Conheço os 5 níveis de permissão (`Read`, `Triage`, `Write`, `Maintain`, `Admin`) e o princípio do menor privilégio.
- [ ] Entendo a importância da exigência de **2FA** e a evolução de **Branch Protection Rules** para **Repository Rulesets**.

---

## 📚 Referências

- [GitHub Docs: Sobre organizações](https://docs.github.com/pt/organizations/collaborating-with-groups-in-organizations/about-organizations)
- [GitHub Docs: Funções em uma organização](https://docs.github.com/pt/organizations/managing-peoples-access-to-your-organization-with-roles/roles-in-an-organization)
- [GitHub Docs: Funções de repositório para uma organização](https://docs.github.com/pt/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization)
- [GitHub Docs: Sobre conjuntos de regras (Repository Rulesets)](https://docs.github.com/pt/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- [GitHub Docs: Exigindo autenticação de dois fatores na organização](https://docs.github.com/pt/organizations/keeping-your-organization-secure/managing-two-factor-authentication-for-your-organization/requiring-two-factor-authentication-in-your-organization)

---

[⬅️ Anterior: 03. GitHub Projects](03-github-projects.md) | [📚 Índice](./README.md) | [Próximo: Guias Práticos ➡️](../guias/README.md)
