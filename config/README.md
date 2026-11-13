# Configuração do site (`config/`)

Metadados publicados com o site estático — **não** são páginas de jogo.

| Arquivo | Finalidade |
|---------|------------|
| `manifest.webmanifest` | PWA: nome, cores, `start_url`/`scope` relativos à raiz do site (`../`) |
| `robots.txt` | Permissão de indexação; no GitHub Pages é copiado para `/robots.txt` no deploy |

O `index.html` referencia o manifest em `config/manifest.webmanifest`.
