from __future__ import annotations

from typing import Type

from gamemix import theme
from gamemix.games.alvo_game import AlvoGame
from gamemix.games.base import BaseGame
from gamemix.games.matematica_game import MatematicaGame
from gamemix.games.memoria_game import MemoriaGame
from gamemix.games.ordenar_game import OrdenarGame
from gamemix.games.semaforo_game import SemaforoGame
from gamemix.games.sequencia_game import SequenciaGame
from gamemix.games.snake_game import SnakeGame
from gamemix.games.stub import StubGame
from gamemix.games.tetris_game import TetrisGame
from gamemix.ui import GameCardMeta

_IMPLEMENTED: dict[str, Type[BaseGame]] = {
    SnakeGame.id: SnakeGame,
    MemoriaGame.id: MemoriaGame,
    MatematicaGame.id: MatematicaGame,
    AlvoGame.id: AlvoGame,
    SemaforoGame.id: SemaforoGame,
    OrdenarGame.id: OrdenarGame,
    SequenciaGame.id: SequenciaGame,
    TetrisGame.id: TetrisGame,
}

_CATALOG = (
    (SnakeGame, SnakeGame.accent),
    (MemoriaGame, MemoriaGame.accent),
    (MatematicaGame, MatematicaGame.accent),
    (AlvoGame, AlvoGame.accent),
    (SemaforoGame, SemaforoGame.accent),
    (OrdenarGame, OrdenarGame.accent),
    (SequenciaGame, SequenciaGame.accent),
    (TetrisGame, TetrisGame.accent),
    ("espaco", "Guerra espacial", "10 fases no espaço", "🚀", theme.PALETTE.ink),
    ("corrida", "Corrida", "Chegue na linha de chegada", "🏎️", theme.PALETTE.coral),
    ("futebol", "Pênalti", "Chute no gol", "⚽", theme.PALETTE.mint),
    ("pescaria", "Pescaria", "Pegue os peixes", "🎣", theme.PALETTE.sky),
    ("quebra", "Quebra-cabeça", "Monte a cena", "🧩", theme.PALETTE.orange),
    ("animais", "Animais", "Conheça os bichos", "🐾", theme.PALETTE.marker),
    ("colorir", "Colorir", "Pinte com calma", "🎨", theme.PALETTE.coral),
    ("tesouro", "Tesouro", "Ache o baú", "🗺️", theme.PALETTE.marker_deep),
    ("ingles", "Inglês", "Palavras divertidas", "🇬🇧", theme.PALETTE.sky),
    ("ligar", "Ligar", "Una os pares", "🔗", theme.PALETTE.grape),
    ("blocos", "Blocos", "Empilhe com lógica", "📦", theme.PALETTE.orange),
    ("sombras", "Sombras", "Ache a sombra certa", "👤", theme.PALETTE.ink_soft),
)


def _meta_from_class(cls: Type[BaseGame], accent: tuple[int, int, int]) -> GameCardMeta:
    return GameCardMeta(cls.id, cls.title, cls.goal, cls.emoji, accent)


GAME_CARDS: list[GameCardMeta] = []
for entry in _CATALOG:
    if isinstance(entry[0], type) and issubclass(entry[0], BaseGame):
        GAME_CARDS.append(_meta_from_class(entry[0], entry[1]))
    else:
        gid, title, goal, emoji, accent = entry  # type: ignore[misc]
        GAME_CARDS.append(GameCardMeta(gid, title, goal, emoji, accent))


class _StubFactory:
    def __init__(self, meta: GameCardMeta) -> None:
        self.meta = meta

    def __call__(self, app) -> BaseGame:
        class OneStub(StubGame):
            id = self.meta.game_id
            title = self.meta.title
            goal = self.meta.goal
            emoji = self.meta.emoji
            accent = self.meta.accent

        return OneStub(app)


def create_game(game_id: str, app) -> BaseGame:
    if game_id in _IMPLEMENTED:
        return _IMPLEMENTED[game_id](app)
    meta = next((c for c in GAME_CARDS if c.game_id == game_id), None)
    if meta:
        return _StubFactory(meta)(app)
    raise KeyError(game_id)
