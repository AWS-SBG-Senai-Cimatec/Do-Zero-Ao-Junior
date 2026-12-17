# 02. GitHub Pages

> 📍 **Trilha:** [Módulo 04](../../README.md) › [GitHub](../README.md) › [Recursos](./README.md)

O **GitHub Pages** é um serviço gratuito de hospedagem de **sites estáticos** (HTML, CSS e JavaScript) diretamente a partir de um repositório do GitHub, sem precisar configurar ou pagar por um servidor próprio.

É amplamente usado para publicar:

- portfólios profissionais e currículos interativos;
- documentações técnicas de projetos (MkDocs, Docusaurus, VitePress);
- landing pages e projetos front-end (HTML/CSS/JS puro, React, Vite, Vue).

---

## 1. Fluxo de Publicação

```mermaid
flowchart LR
    C["Código no Repositório<br/>(HTML/CSS/JS ou React/Vite)"] --> B{"Método de Publicação"}
    B -- "Deploy from a branch" --> BR["Branch main<br/>(/ ou /docs)"]
    B -- "GitHub Actions" --> ACT["Workflow faz Build<br/>(npm run build → dist/)"]
    BR --> SITE["Site Publicado com HTTPS<br/>https://usuario.github.io/..."]
    ACT --> SITE
```

---

## 2. Site de Usuário vs. Site de Projeto

O GitHub Pages oferece dois tipos principais de endereço:

| Característica | Site de Usuário ou Organização | Site de Projeto |
| :--- | :--- | :--- |
| **Nome obrigatório do repositório** | `<usuario>.github.io` (ou `<org>.github.io`) | Qualquer nome (ex.: `meu-portfolio`, `docs-api`) |
| **URL publicada** | `https://<usuario>.github.io/` | `https://<usuario>.github.io/<nome-do-repo>/` |
| **Quantidade por conta** | 1 por conta ou organização | Ilimitados (1 por repositório) |
| **Uso típico** | Página pessoal principal ou portal da organização | Demo ou documentação de um projeto específico |

---

## 3. Exemplo Mínimo de Página (`index.html`)

Para publicar um site estático simples, basta ter um arquivo `index.html` na raiz do repositório (ou dentro da pasta `/docs`):

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Meu Projeto no GitHub Pages</title>
</head>
<body>
  <main>
    <h1>Olá, GitHub Pages!</h1>
    <p>Site estático publicado diretamente do meu repositório.</p>
  </main>
</body>
</html>
```

### Publicação Básica (por Branch)

1. Acesse o repositório no GitHub e abra **Settings → Pages**.
2. Em **Build and deployment → Source**, selecione **Deploy from a branch**.
3. Escolha a branch (ex.: `main`) e a pasta onde está o `index.html`: `/ (root)` ou `/docs`.
4. Clique em **Save**.

Em alguns minutos, o GitHub exibirá a URL ativa no topo da página **Settings → Pages**.

---

## 4. Publicação Moderna via GitHub Actions (React, Vite, Docs)

Projetos modernos escritos em **React**, **Vite**, **TypeScript** ou geradores de documentação precisam passar por uma etapa de **build** (que gera a pasta `dist/` ou `build/`) antes de ir ao ar.

Nesse caso, em **Settings → Pages → Source**, escolha **GitHub Actions** e crie um workflow (ex.: `.github/workflows/pages.yml`) que:

1. Faz checkout do código (`actions/checkout@v4`);
2. Instala dependências e roda o build (`npm ci && npm run build`);
3. Envia a pasta gerada com `actions/upload-pages-artifact@v3`;
4. Publica automaticamente com `actions/deploy-pages@v4`.

> [!TIP]
> Ao publicar um projeto Vite/React em um **Site de Projeto** (`usuario.github.io/meu-repo/`), lembre-se de configurar o caminho base (ex.: `base: '/meu-repo/'` no `vite.config.js`) para que arquivos CSS, imagens e scripts carreguem corretamente.

---

## 5. Domínio Customizado e HTTPS

Você não precisa ficar preso ao endereço `.github.io`:

- **Domínio próprio:** é possível apontar um domínio comprado por você (como `meusite.dev`) configurando os registros DNS no seu provedor e informando o domínio em **Settings → Pages → Custom domain** (o GitHub cria um arquivo `CNAME` no repositório).
- **HTTPS gratuito:** o GitHub provisiona automaticamente um certificado TLS/SSL via Let's Encrypt. Basta manter marcada a opção **Enforce HTTPS**.

---

## 6. Limitações Importantes

Antes de escolher o GitHub Pages, conheça seus limites:

> [!IMPORTANT]
> **Apenas sites estáticos:** o GitHub Pages **não** executa código de servidor (Node.js, Python, PHP, Java) nem hospeda bancos de dados. Para APIs e backends, utilize plataformas como AWS, Render, Railway ou Fly.io.

- **Repositórios privados:** sites de repositórios públicos são gratuitos; para publicar GitHub Pages a partir de um repositório **privado**, é necessário plano pago (GitHub Pro, Team ou Enterprise).
- **Uso e tamanho:** recomendado para sites de até 1 GB e uso não comercial pesado (evite usar como serviço de hospedagem de arquivos grandes ou streaming).

---

## ✅ Checklist de Revisão

- [ ] Entendo a diferença entre **Site de Usuário** (`usuario.github.io`) e **Site de Projeto** (`usuario.github.io/repo`).
- [ ] Sei publicar um site estático simples via branch (`/` ou `/docs`).
- [ ] Entendo quando e por que usar **GitHub Actions** para publicar projetos que exigem etapa de build (React, Vite, docs).
- [ ] Sei que o GitHub Pages suporta domínio customizado com **HTTPS** automático.
- [ ] Conheço as limitações do serviço (apenas estático e regra de plano para repositórios privados).

---

## 📚 Referências

- [GitHub Docs: Sobre o GitHub Pages](https://docs.github.com/pt/pages/getting-started-with-github-pages/about-github-pages)
- [GitHub Docs: Configurando uma fonte de publicação para o site do GitHub Pages](https://docs.github.com/pt/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [GitHub Docs: Usando fluxos de trabalho personalizados do GitHub Actions com o GitHub Pages](https://docs.github.com/pt/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
- [GitHub Docs: Configurando um domínio personalizado](https://docs.github.com/pt/pages/configuring-a-custom-domain-for-your-github-pages-site)

---

[⬅️ Anterior: 01. GitHub Actions](01-actions.md) | [📚 Índice](./README.md) | [Próximo: 03. GitHub Projects ➡️](03-github-projects.md)
