# Testes E2E (`tests/`)

Playwright — `npm test` / `npm run ci`.

| Arquivo | Cobertura |
|---------|-----------|
| `auditoria.spec.js` | Acessibilidade e consistência geral |
| `jogos.spec.js` | Abertura e fluxo básico dos jogos |
| `fases-completas.spec.js` | Progressão de fases |
| `stress-jogos.spec.js` | Carga leve em sequência |
| `helpers.js` | Utilitários compartilhados |
| `tetris-engine.mjs` | Teste unitário do motor Tetris |

Configuração: `playwright.config.js` na raiz do repositório.
