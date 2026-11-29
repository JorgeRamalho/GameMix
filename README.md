# GameMix

**Ateliê de microjogos educativos para crianças (3–8 anos), em português, com progresso em 10 fases, sem anúncios e pensado para toque na tela.**

🌐 **Site:** [https://gamemix.vercel.app/](https://gamemix.vercel.app/) · **Repositório:** [github.com/JorgeRamalho/GameMix](https://github.com/JorgeRamalho/GameMix)

[![Testes E2E](https://img.shields.io/badge/E2E-Playwright-2b2a4a?style=flat&logo=playwright&labelColor=ffe14a)](./tests/)
[![PWA](https://img.shields.io/badge/PWA-instalável-3dce8b?style=flat)](./config/manifest.webmanifest)
[![Python](https://img.shields.io/badge/Python-desktop-4dabf7?style=flat)](./python/)

## Versões do produto

| Canal | Pasta | Uso |
|-------|--------|-----|
| **Web / PWA** | raiz (`index.html`) | Produção — 20 jogos, voz, offline após instalar |
| **Python / Pygame** | [`python/`](./python/) | Laboratório, escolas, desktop offline |

Roadmap detalhado: [`docs/roadmap.md`](./docs/roadmap.md).

## Início rápido (web)

```bash
npm install
npm run dev
```

Abre em `http://127.0.0.1:4173`. Instale como app pelo navegador (menu → instalar). Publicação e **link público + download**: [`docs/CLOUD.md`](./docs/CLOUD.md) · página [`pages/baixar.html`](./pages/baixar.html).

Mapa de pastas: [`docs/ESTRUTURA.md`](./docs/ESTRUTURA.md).

## Início rápido (Python)

```bash
cd python
python -m venv .venv
.\.venv\Scripts\activate   # Windows
pip install -r requirements.txt
python main.py
```

Executável Windows: `.\python\scripts\build_exe.ps1`

## Qualidade

```bash
npm test          # Playwright — mobile, tablet, desktop
npm run ci        # igual ao CI no GitHub
```

## Documentação

- [Design system](./docs/design-system.md) — marca e cores  
- [Para educadores](./pages/educadores.html) — habilidades e BNCC  
- [Privacidade](./pages/privacidade.html) — LGPD, dados locais  
- [Modelo de negócio](./docs/modelo-negocio.md)  
- [Painel de métricas](./pages/metricas.html) — uso local (opcional)  
- [Sobre](./pages/sobre.html)

## Pitch (uma frase)

GameMix transforma brincadeira curta em aprendizado mensurável: memória, contagem, coordenação e vocabulário — com estrelas, fases e voz em português.

## Licença e créditos

Projeto educacional. Fotos de animais: ver [`assets/animals/CREDITS.md`](./assets/animals/CREDITS.md).

## Autor

**Jorge R. Barbosa** · [LinkedIn](https://www.linkedin.com/in/jorge-ramalho-barbosa-aabb0417b/) · [GitHub](https://github.com/JorgeRamalho) · contato: 41 99143-4153
