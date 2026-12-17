# Guia 04: Criando um Perfil e README de Destaque

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Guias Práticos](./README.md)

## 🎯 Cenário, Objetivos e Pré-requisitos

### Cenário

Você está se candidatando a um estágio ou à primeira vaga júnior. A pessoa que recruta recebe o seu currículo, abre o link do seu GitHub e, em **poucos segundos**, decide se vale a pena explorar seus projetos mais a fundo. O que ela vê primeiro é a página do seu **perfil** — e ela funciona como a vitrine técnica da sua carreira.

### Objetivos

Ao final deste guia, você será capaz de:

- Configurar foto, bio, localização e links sociais que transmitem profissionalismo.
- Criar o **repositório especial** (`seu-usuario/seu-usuario`) que exibe um `README.md` no topo do perfil.
- Estruturar um README limpo, direto e aprovado no **teste dos 10 segundos**.
- Selecionar e apresentar seus **Repositórios Fixados (Pinned Repositories)** com impacto real.
- Evitar armadilhas comuns como badges quebrados, poluição visual e excesso de dependências externas.

### Pré-requisitos

- Uma conta no [GitHub](https://github.com/).
- Conhecimento básico de Markdown ([GitHub Flavored Markdown](../conceitos/07-github-flavored-markdown.md)) e [Repositórios](../conceitos/01-repositories.md).
- Pelo menos 2 ou 3 repositórios públicos que você queira destacar (podem ser projetos de estudo bem documentados).

---

## 🗺️ Visão Geral do Fluxo

Um perfil forte no GitHub não depende de animações exageradas: ele combina **identidade clara**, **README especial objetivo** e **projetos bem documentados** logo abaixo.

```mermaid
flowchart TD
    P["Perfil Profissional no GitHub"] --> A["1. Foto, Bio e Links Sociais"]
    P --> B["2. Repositório Especial (README.md)"]
    P --> C["3. Repositórios Fixados (Pinned)"]
    A --> A1["Foto nítida, nome real, foco de carreira e LinkedIn"]
    B --> B1["Apresentação + Stack real + Projetos com impacto + Contato"]
    C --> C1["Até 6 melhores projetos com descrição, topics e README próprio"]
```

---

## 🛠️ Passo a Passo Prático

### 1. Ajuste foto, bio e links sociais

Antes mesmo de criar o README especial, capriche na barra lateral do seu perfil (clique em **Edit profile**):

- **Foto de perfil:** use uma imagem nítida do seu rosto, com boa iluminação e fundo neutro (evite memes ou imagens genéricas).
- **Nome:** use seu nome real (o mesmo que está no currículo e no LinkedIn).
- **Bio:** uma frase curta com seu foco atual. Exemplo: `Estudante de Engenharia de Software | Back-end com Python, Git e AWS`.
- **Localização e links:** adicione cidade/estado, LinkedIn e, se tiver, portfólio pessoal.

---

### 2. Crie o repositório especial do perfil

O GitHub exibe automaticamente o `README.md` no topo do seu perfil quando você cria um repositório público com **exatamente o mesmo nome do seu username**:

1. No topo direito do GitHub, clique em **+ → New repository**.
2. Em **Repository name**, digite **exatamente o seu username** (ex.: se o usuário é `robson-dev`, o repositório será `robson-dev/robson-dev`).
3. O GitHub exibirá um aviso destacando que esse é um **repositório especial**. Se o aviso não aparecer, verifique se há diferença de letras ou hífens.
4. Deixe a visibilidade como **Public**.
5. Marque **Add a README file** e clique em **Create repository**.

Você pode editar o arquivo direto na interface web ou cloná-lo para trabalhar no seu editor:

```bash
git clone git@github.com:seu-usuario/seu-usuario.git
cd seu-usuario
```

---

### 3. Estruture as seções essenciais do README

Um bom README de perfil responde rapidamente: *quem é você, com o que trabalha, o que já construiu e como entrar em contato*.

| Seção | O que colocar |
| --- | --- |
| **Apresentação pessoal** | Nome, curso ou área de atuação e uma frase direta sobre o que você busca |
| **Tecnologias em foco** | Apenas linguagens, frameworks e ferramentas que você realmente estuda ou usa |
| **Projetos em destaque** | 3 a 5 projetos com **link** e **impacto real**: qual problema resolvem e o que você aprendeu |
| **Estatísticas dinâmicas** | Cards opcionais de atividade ou linguagens mais usadas |
| **Contato** | LinkedIn, e-mail profissional e site/portfólio, se tiver |

#### Modelo enxuto pronto para adaptar

````markdown
# Olá, eu sou o Robson

Estudante de Engenharia de Software no SENAI CIMATEC, em busca de estágio em desenvolvimento back-end e cloud.

## 🛠️ Tecnologias em foco

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat)

## 🚀 Projetos em destaque

- **[controle-de-gastos](https://github.com/robson-dev/controle-de-gastos):** API em Python que ajudou minha turma a organizar as despesas do evento do curso.
- **[trilha-do-zero-ao-junior](https://github.com/robson-dev/trilha):** conteúdos sobre Git e GitHub produzidos em equipe no AWS Student Builder Group.

## 📊 Estatísticas

![Estatísticas do GitHub](https://github-readme-stats.vercel.app/api?username=robson-dev&show_icons=true)

## 📫 Contato

- [LinkedIn](https://www.linkedin.com/in/seu-perfil)
- [seu.email@exemplo.com](mailto:seu.email@exemplo.com)
````

> [!NOTE]
> Serviços de terceiros como o `github-readme-stats` (hospedado gratuitamente na Vercel) podem sofrer instabilidades temporárias ou atingir limites de requisição (*rate limit*), exibindo uma imagem quebrada no seu perfil. Encare esses cards como um extra opcional — seu README precisa continuar excelente mesmo sem eles.

---

### 4. Configure seus Repositórios Fixados (Pinned Repositories)

Logo abaixo do README do perfil, o GitHub mostra até **6 repositórios fixados**. Se você não escolher quais fixar, o GitHub exibirá seus repositórios mais recentes ou populares, que nem sempre representam o seu melhor trabalho.

1. Na página do seu perfil, clique em **Customize your pins**.
2. Selecione de **3 a 6 projetos** que melhor demonstrem suas habilidades atuais.
3. Em cada repositório fixado, garanta que ele tenha:
   - **Descrição curta** preenchida no topo direito (*About*).
   - **Topics** relevantes (ex.: `python`, `fastapi`, `aws`, `git`).
   - Um **`README.md` próprio** explicando o problema resolvido, como rodar o projeto e capturas de tela ou exemplos de uso.

---

### 5. Aplique o teste dos 10 segundos e evite exageros

O que evitar no seu perfil:

- **Poluição visual:** excesso de GIFs, banners gigantes, cores conflitantes e animações que distraem da leitura.
- **Badges de tecnologias que você nunca usou:** listar uma stack que você não domina costuma gerar perguntas difíceis na entrevista técnica.
- **Projetos sem contexto:** um link solto sem explicação não comunica o valor do que você construiu.
- **Dados pessoais sensíveis:** nunca publique endereço residencial, CPF ou telefone pessoal.

> [!TIP]
> **Teste dos 10 segundos:** peça a um colega para abrir `github.com/seu-usuario` (no computador e no celular) e dizer, em até 10 segundos, quem você é, qual sua área de interesse e qual projeto mais chamou atenção. Se ele não conseguir, simplifique o README.

---

## 🧯 Resolução de Problemas Comuns

| Problema | Causa Provável | Como Resolver |
| --- | --- | --- |
| O `README.md` não aparece no meu perfil | O nome do repositório não é idêntico ao username ou o repositório está **Private**. | Confira se o nome bate exatamente com seu username (incluindo hífens) e altere a visibilidade para **Public** em **Settings → Danger Zone**. |
| Um badge do Shields.io aparece sem ícone ou quebrado | O parâmetro `?logo=...` usa um slug antigo ou removido do Simple Icons (como `?logo=amazonaws`). | Use um badge textual limpo (ex.: `https://img.shields.io/badge/AWS-232F3E?style=flat`) ou verifique o slug atual no site do [Simple Icons](https://simpleicons.org/). |
| Card de estatísticas mostra erro ou não carrega | Instabilidade ou *rate limit* da instância pública do `github-readme-stats`. | Aguarde normalizar, hospede sua própria instância ou remova o card — projetos bem documentados valem muito mais que gráficos de estatística. |
| Perfil parece confuso no celular | Tabelas muito largas ou imagens com largura fixa quebram o layout mobile. | Prefira listas simples em Markdown e confira seu perfil abrindo no navegador do smartphone. |

---

## ✅ Checklist de Conclusão

- [ ] Atualizei minha foto de perfil, nome real, bio objetiva e links (LinkedIn/contato).
- [ ] Criei o repositório especial público com o nome exato do meu username.
- [ ] Escrevi um `README.md` limpo com apresentação, tecnologias reais, projetos com impacto e contato.
- [ ] Conferi se todos os badges e links renderizam corretamente (sem ícones quebrados).
- [ ] Fixei de 3 a 6 **Pinned Repositories** com descrição, topics e `README.md` próprio.
- [ ] Fiz o **teste dos 10 segundos** no computador e no celular.

---

## 📚 Referências

- [GitHub Docs — Gerenciando o README do seu perfil](https://docs.github.com/pt/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme)
- [GitHub Docs — Sobre o seu perfil](https://docs.github.com/pt/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/about-your-profile)
- [GitHub Docs — Fixar itens em seu perfil](https://docs.github.com/pt/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/pinning-items-to-your-profile)
- [Shields.io — Badges de qualidade para projetos Open Source](https://shields.io/)
- [GitHub Readme Stats (repositório oficial)](https://github.com/anuraghazra/github-readme-stats)

---

[⬅️ Anterior: Guia 03 — GitHub Flow na Prática](./guia-03-fluxo-em-equipe-github-flow-na-pratica.md) | [📚 Índice de Guias](./README.md) | [Próximo: Guia 05 — Resolvendo Conflitos de PR ➡️](./guia-05-resolvendo-conflitos-de-pr-no-github.md)
