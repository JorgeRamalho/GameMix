# JavaScript (`js/`)

| Caminho | Função |
|---------|--------|
| `app.js` | Bootstrap do shell: menu, fases, preferências, navegação |
| `engine.js` | Ciclo de vida do jogo ativo |
| `art.js` | Helpers visuais compartilhados |
| `games/` | Um módulo por minijogo + `index.js` (registro) |
| `lib/` | Narrador, fases, progresso, analytics, `siteBase.js` |
| `lib/arcade/` | Motores Tetris, corrida, espaço |
| `pages/` | Scripts só para HTML em `pages/` |

Convenção: módulos ES (`import`/`export`); entrada principal via `index.html` → `app.js`.
