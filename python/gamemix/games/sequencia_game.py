from __future__ import annotations

import pygame

from gamemix import theme
from gamemix.games.base import BaseGame

COLORS = (
    ("Vermelho", theme.PALETTE.coral),
    ("Azul", theme.PALETTE.sky),
    ("Verde", theme.PALETTE.mint),
    ("Roxo", theme.PALETTE.grape),
)


class SequenciaGame(BaseGame):
    id = "sequencia"
    title = "Sequência"
    goal = "Repita as cores na ordem"
    emoji = "🎵"
    accent = theme.PALETTE.grape

    def setup_phase(self, phase_index: int) -> None:
        self.length = min(2 + phase_index, 8)
        self.sequence = [self.rng.randrange(len(COLORS)) for _ in range(self.length)]
        self.player_step = 0
        self.showing = True
        self._show_index = 0
        self._flash_until = pygame.time.get_ticks() + 600
        self.input_enabled = False
        self._layout()

    def _layout(self) -> None:
        self._buttons.clear()
        w = self.app.screen.get_width()
        bw, gap = 140, 20
        x0 = (w - (len(COLORS) * bw + (len(COLORS) - 1) * gap)) // 2
        y = 240
        for i, (label, col) in enumerate(COLORS):
            rect = pygame.Rect(x0 + i * (bw + gap), y, bw, 100)
            self.add_button(
                rect,
                label[:1],
                lambda idx=i: self._tap(idx),
                accent=col,
                enabled=False,
            )
        self._highlight = -1

    def _tap(self, idx: int) -> None:
        if not self.input_enabled or self.won:
            return
        if idx == self.sequence[self.player_step]:
            self.player_step += 1
            self._highlight = idx
            self.app.sounds.success()
            if self.player_step >= len(self.sequence):
                self.complete_phase("Ouvido certinho!")
        else:
            self.feedback("Ouça de novo…", "bad", 1000)
            self.app.sounds.error()
            self.player_step = 0
            self.showing = True
            self._show_index = 0
            self._flash_until = pygame.time.get_ticks() + 500
            self.input_enabled = False

    def update(self, dt: float) -> None:
        now = pygame.time.get_ticks()
        if self.showing and now >= self._flash_until:
            if self._show_index < len(self.sequence):
                self._highlight = self.sequence[self._show_index]
                self._show_index += 1
                self._flash_until = now + 450
            else:
                self._highlight = -1
                self.showing = False
                self.input_enabled = True
                for b in self._buttons:
                    b.enabled = True
        elif self.showing:
            pass
        elif now >= self._flash_until and self._highlight >= 0:
            self._highlight = -1

    def draw(self, surface: pygame.Surface) -> None:
        msg = "Observe…" if self.showing else "Sua vez!"
        tip = theme.display_font(28).render(msg, True, theme.PALETTE.ink)
        surface.blit(tip, tip.get_rect(center=(self.app.screen.get_width() // 2, 180)))
        for i, btn in enumerate(self._buttons):
            if i == self._highlight:
                glow = btn.rect.inflate(12, 12)
                theme.rounded_rect(surface, glow, theme.PALETTE.marker, radius=24)
        self.draw_hud(surface)
