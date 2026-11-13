# Estrutura do repositório GameMix

Padrão de pastas voltado a **site estático na raiz**, **Python em laboratório** e **documentação explícita**. A raiz do projeto mantém só o ponto de entrada web (`index.html`) e arquivos de configuração indispensáveis.

## Visão geral

```
Projeto-GameMix/
├── index.html              # único HTML na raiz — app dos 20 jogos (PWA)
├── package.json            # scripts npm (dev, testes)
├── package-lock.json
├── playwright.config.js    # E2E Playwright
├── README.md               # porta de entrada do repositório (GitHub)
├── .gitignore
├── .nojekyll               # GitHub Pages não ignora pastas com _
│
├── config/                 # metadados do site (não são páginas)
├── pages/                  # HTML institucional / download / métricas
├── css/                    # estilos
├── js/                     # app, jogos, bibliotecas
├── assets/                 # ícone, imagens
├── downloads/              # GameMix.exe servido estaticamente (opcional no git)
├── docs/                   # documentação de produto e deploy
├── scripts/                # servidor local, share, publicação
├── tests/                  # Playwright
├── python/                 # versão desktop Pygame (canal separado)
└── .github/workflows/      # CI: Pages + release desktop
```

## Raiz enxuta

| Arquivo | Função |
|---------|--------|
| `index.html` | Única página de jogos; shell do PWA |
| `package.json` / `package-lock.json` | `npm run dev`, `npm test` |
| `playwright.config.js` | Configuração de testes |
| `README.md` | Resumo e links (convenção GitHub) |
| `.gitignore` | Exclusões de build, `node_modules`, venv |
| `.nojekyll` | Deploy estático no GitHub Pages |

**Não** colocar na raiz: outras páginas `.html`, builds, relatórios de teste ou binários soltos.

## Pastas por responsabilidade

Cada pasta principal tem um `README.md` com **um bloco por arquivo** (o que é, quem usa).

| Pasta | Conteúdo |
|-------|----------|
| [`config/`](../config/README.md) | PWA (`manifest.webmanifest`), `robots.txt` (copiado para a raiz do site no deploy) |
| [`pages/`](../pages/README.md) | `baixar`, `sobre`, `educadores`, `privacidade`, `métricas` |
| [`css/`](../css/README.md) | Tema global, arcade, páginas de documentação |
| [`js/`](../js/README.md) | `app.js`, motor, `games/*`, `lib/*`, `pages/*` |
| [`assets/`](../assets/README.md) | `icon.svg`, fotos em `animals/` |
| [`downloads/`](../downloads/README.md) | `.exe` opcional para link direto no site |
| [`docs/`](./README.md) | Roadmap, deploy, nuvem, design, negócio |
| [`scripts/`](../scripts/README.md) | `static.mjs` (dev), `share.mjs`, utilitários |
| [`tests/`](../tests/README.md) | Especificações Playwright |
| [`python/`](../python/README.md) | App desktop, `requirements.txt`, build |

## URLs no ambiente local

| Rota | Arquivo |
|------|---------|
| `/` | `index.html` |
| `/pages/baixar.html` | Download e links públicos |
| `/pages/sobre.html` | Institucional |
| `/config/manifest.webmanifest` | Instalação PWA |

Páginas em `pages/` referenciam recursos com `../` (css, js, assets, docs).

## Deploy (GitHub Pages)

O workflow `pages.yml` copia `config/robots.txt` para `robots.txt` na raiz publicada, para cumprimento da convenção de rastreadores.

## Regras para novos arquivos

1. **Novo jogo** → `js/games/<nome>.js` e registro em `js/games/index.js`; CSS específico só se necessário em `css/`.
2. **Nova página web** → `pages/<nome>.html` + script opcional em `js/pages/`.
3. **Doc de produto** → `docs/`; não misturar com HTML de usuário.
4. **Ferramenta de build** → `scripts/` ou `python/scripts/`.
5. **Evitar** arquivos soltos na raiz — se não for config ou `index.html`, escolha a pasta acima.

## Dois canais do produto

| Canal | Onde vive | Público |
|-------|-----------|---------|
| Web / PWA | `index.html` + `js/` + `css/` | Família, tablet, celular |
| Desktop | `python/` | Escola, offline, laboratório |

Código compartilhado entre canais hoje é conceitual (regras pedagógicas); implementações são independentes.

## Documentação relacionada

- [Deploy](./DEPLOY.md)
- [Nuvem e download](./CLOUD.md)
- [Design system](./design-system.md)
- [Roadmap](./roadmap.md)
