# GameMix (Python)

Recriação do **GameMix** em Python com [Pygame CE](https://github.com/pygame-community/pygame-ce), mantendo a identidade visual do projeto web (`css/gamemix.css`) e a lógica de campanha em **10 fases** com **estrelas** salvas em disco.

## O que está incluído

| Módulo | Função |
|--------|--------|
| `gamemix/theme.py` | Cores, fontes e fundo “cartoon” |
| `gamemix/app.py` | Menu, roteamento e loop principal |
| `gamemix/games/base.py` | Ciclo de fases, feedback e estrelas |
| Jogos jogáveis | Snake, Memória, Matemática, Alvo, Semáforo, Ordenar, Sequência, **Tetris** |
| Demais cartões | Placeholder com mensagem (portação incremental da versão web) |

A versão web original continua em `../` (HTML/JS). Esta pasta é o novo motor em Python.

## Requisitos

- Python 3.10+
- Windows, macOS ou Linux

## Instalação e execução

```bash
cd python
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux/macOS
pip install -r requirements.txt
python main.py
```

## Controles

- **Menu:** clique nos cartões; rolagem do mouse na grade
- **Dentro do jogo:** depende do mini-jogo (setas no Snake, cliques nos demais)
- **ESC** ou **Voltar:** retorna ao menu
- **Som:** botão no canto superior durante o jogo

## Progresso

As estrelas são gravadas em `~/.gamemix/progress.json` (equivalente ao `localStorage` da versão web).

## Executável Windows

```powershell
.\scripts\build_exe.ps1
```

Gera `dist\GameMix.exe` para laboratório escolar.

## Alinhamento com o produto web

Veja [`../docs/roadmap.md`](../docs/roadmap.md) e [`../README.md`](../README.md).

## Próximos passos

1. Portar Espaço e Corrida
2. Colorir em canvas Pygame
3. Narrador `pyttsx3` (português)
