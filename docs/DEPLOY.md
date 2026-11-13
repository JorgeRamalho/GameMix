# Publicar o GameMix na web

## Opção A — Rede local / demo

```bash
npm install
npm run dev
```

Compartilhe o IP da máquina na porta `4173` (mesma rede Wi‑Fi).

## Opção B — Hospedagem estática

Envie a pasta do projeto (sem `node_modules`) para:

- GitHub Pages
- Netlify / Vercel (build = nenhum, publish = raiz)
- Cursor Cloud / `npm run share` (se configurado no seu ambiente)

## PWA

Garanta HTTPS em produção para instalação como app. O manifest PWA está em `config/manifest.webmanifest`.

## Python na escola

Distribua `dist/GameMix.exe` gerado por `python/scripts/build_exe.ps1` ou o instalador do Python + atalho para `main.py`.
