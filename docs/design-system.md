# Design system GameMix

## Tom de voz

- Frases curtas, encorajadoras, em **português brasileiro**
- Evitar negativas longas; preferir “Conta de novo com o dedo.”
- Inglês sempre com explicação em português

## Cores (tokens)

| Token | Hex | Uso |
|-------|-----|-----|
| ink | `#2b2a4a` | Texto, bordas |
| cream | `#fff8e7` | Fundo |
| marker | `#ffe14a` | Marca, CTAs |
| coral | `#ff5d73` | Erro suave, destaque |
| sky | `#4dabf7` | Links, água |
| mint | `#3dce8b` | Sucesso, progresso |
| grape | `#9775fa` | Memória, sequência |

Implementação: `css/gamemix.css` (`:root`) e `python/gamemix/theme.py`.

## Tipografia

- **Títulos:** Fredoka (web), Segoe UI Rounded (fallback)
- **Corpo:** Nunito 700

## Componentes

- Cartões de jogo: borda 4px ink, sombra “sticker” +6px
- Botões: raio 28px, sombra inferior
- Fases: badge + barra de progresso mint

## Emoji como ícone

Cada jogo tem emoji principal no grid e na versão Python — mantém identidade sem assets pesados.

## Motion

Com `data-reduce-motion="1"` no `<html>`, animações e transições são minimizadas (`css/pages.css`).
