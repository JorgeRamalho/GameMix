# Colocar o GameMix na nuvem (site + download)

Sim — você pode ter **um link público** para jogar no navegador e **baixar o `.exe`** na mesma marca.

## Visão geral

| O quê | Onde fica | Como o usuário acessa |
|-------|-----------|------------------------|
| Site (20 jogos + PWA) | Hospedagem estática | `https://seu-dominio/` |
| Download Windows | Pasta `downloads/` ou GitHub Releases | `https://seu-dominio/pages/baixar.html` |

## Passo 1 — Preparar o instalador na pasta do site

No seu PC (já feito uma vez):

```powershell
cd "J:\AREA DE TRABALHO\Fron_End\Projetos\Projeto-GameMix\python"
.\scripts\build_exe.ps1
New-Item -ItemType Directory -Force -Path "..\downloads"
Copy-Item ".\dist\GameMix.exe" "..\downloads\GameMix.exe"
```

O arquivo `downloads/GameMix.exe` será servido junto com o site.

## Passo 2 — GitHub (recomendado, grátis)

1. Crie um repositório no GitHub (público para Pages grátis).
2. Envie o projeto (`git init`, commit, push) — **não** envie `node_modules`, `.venv`, `python/build`.
3. No GitHub: **Settings → Pages → Source: GitHub Actions**.
4. O workflow `.github/workflows/pages.yml` publica o site a cada push na `main`.
5. Em alguns minutos: `https://<seu-usuario>.github.io/<repo>/`

Configure a URL na página de download editando em `pages/baixar.html` (no `<head>`):

```html
<meta name="gamemix:public-url" content="https://seu-usuario.github.io/gamemix/">
```

Opcional — Releases para o `.exe` (sem commitar o binário no git):

```html
<meta name="gamemix:github-release" content="https://github.com/seu-usuario/gamemix/releases/latest/download/GameMix.exe">
```

Use o workflow `.github/workflows/release-desktop.yml` (build no Windows na nuvem).

## Passo 3 — Alternativas rápidas

| Serviço | Site | Download |
|---------|------|----------|
| **Netlify** | Arraste a pasta do projeto | Inclua `downloads/GameMix.exe` |
| **Vercel** | Deploy da raiz | Idem |
| **Cloudflare Pages** | Conecte o Git | Idem |

Todos servem HTML estático; o GameMix não precisa de servidor Node em produção.

## Passo 4 — Domínio próprio (opcional)

No provedor, aponte CNAME para GitHub Pages / Netlify e atualize `gamemix:public-url`.

## O que **não** fazer

- Cursor **Share** / `origin.cursor.com` guarda cópia **privada** — ótimo para backup, **não** substitui site público de download.
- Não hospede chaves ou `.env` no repositório.

## Testar antes de publicar

```bash
npm run dev
```

Abra `http://127.0.0.1:4173/pages/baixar.html` e teste o link do `.exe`.

## Tamanho

O `GameMix.exe` tem ~16 MB — cabe em Pages e Netlify. Git LFS só se passar de 100 MB.
