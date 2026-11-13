from __future__ import annotations

from dataclasses import dataclass

import pygame

from gamemix import theme
from gamemix.games.base import BaseGame
from gamemix.rng import shuffle

ICONS = (
    ("estrelas", "⭐"),
    ("maçãs", "🍎"),
    ("peixinhos", "🐟"),
    ("bolinhas", "⚽"),
)


@dataclass
class MathRound:
    prompt: str
    answer: int
    options: list[int]
    display: str


def options_around(answer: int) -> list[int]:
    opts = {answer}
    for d in range(1, 5):
        if answer - d >= 1:
            opts.add(answer - d)
        if len(opts) >= 3:
            break
        if answer + d <= 9:
            opts.add(answer + d)
        if len(opts) >= 3:
            break
    return sorted(opts)[:3]


def generate_round(rng) -> MathRound:
    if rng.random() < 0.5:
        name, emoji = rng.choice(ICONS)
        count = rng.randint(1, 5)
        return MathRound(
            f"Quantas {name}?",
            count,
            options_around(count),
            emoji * count,
        )
    a = rng.randint(1, 3)
    b = rng.randint(1, 5 - a)
    ans = a + b
    _, emoji = rng.choice(ICONS)
    return MathRound(
        f"Quanto é {a} + {b}?",
        ans,
        options_around(ans),
        emoji * a + "  +  " + emoji * b,
    )


class MatematicaGame(BaseGame):
    id = "matematica"
    title = "Matemática"
    goal = "10 fases de contar e somar"
    emoji = "🔢"
    accent = theme.PALETTE.orange

    def setup_phase(self, phase_index: int) -> None:
        self.round = generate_round(self.rng)
        self._buttons.clear()
        w = self.app.screen.get_width()
        y = self.app.screen.get_height() - 100
        opts = shuffle(self.round.options, self.rng)
        bw = 100
        gap = 20
        total = len(opts) * bw + (len(opts) - 1) * gap
        x0 = (w - total) // 2
        for i, opt in enumerate(opts):
            rect = pygame.Rect(x0 + i * (bw + gap), y, bw, 64)
            self.add_button(
                rect,
                str(opt),
                lambda v=opt: self._choose(v),
                accent=theme.PALETTE.marker,
            )

    def _choose(self, value: int) -> None:
        if self.won:
            return
        if value == self.round.answer:
            self.complete_phase("Você contou tudo!")
        else:
            self.feedback("Conta de novo com o dedo.", "bad", 1200)
            self.app.sounds.error()

    def draw(self, surface: pygame.Surface) -> None:
        self.draw_hud(surface)
        cx = surface.get_width() // 2
        prompt = theme.display_font(32).render(self.round.prompt, True, theme.PALETTE.ink)
        surface.blit(prompt, prompt.get_rect(center=(cx, 200)))
        visual = theme.display_font(40).render(self.round.display, True, theme.PALETTE.ink_soft)
        surface.blit(visual, visual.get_rect(center=(cx, 280)))
