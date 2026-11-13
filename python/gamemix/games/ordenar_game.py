from __future__ import annotations

import pygame

from gamemix import theme
from gamemix.games.base import BaseGame
from gamemix.rng import shuffle


class OrdenarGame(BaseGame):
    id = "ordenar"
    title = "Ordenar"
    goal = "Toque os números do menor ao maior"
    emoji = "📊"
    accent = theme.PALETTE.sky

    def setup_phase(self, phase_index: int) -> None:
        n = min(3 + phase_index // 2, 8)
        pool = list(range(1, n + 1))
        self.order = pool[:]
        self.shown = shuffle(pool, self.rng)
        self.next_expected = 1
        self._buttons.clear()
        w = self.app.screen.get_width()
        bw, gap = 88, 16
        total = n * bw + (n - 1) * gap
        x0 = (w - total) // 2
        y = 220
        for i, num in enumerate(self.shown):
            rect = pygame.Rect(x0 + i * (bw + gap), y, bw, 88)
            self.add_button(rect, str(num), lambda v=num: self._pick(v), accent=theme.PALETTE.paper)

    def _pick(self, value: int) -> None:
        if self.won or value != self.next_expected:
            if value != self.next_expected:
                self.feedback("Comece pelo menor número.", "bad", 1000)
                self.app.sounds.error()
            return
        self.next_expected += 1
        self.app.sounds.success()
        if self.next_expected > len(self.order):
            self.complete_phase("Números na ordem certa!")

    def draw(self, surface: pygame.Surface) -> None:
        self.draw_hud(surface)
        tip = theme.body_font(22).render("Próximo:", True, theme.PALETTE.ink_soft)
        nx = theme.display_font(48).render(str(self.next_expected), True, theme.PALETTE.ink)
        cx = surface.get_width() // 2
        surface.blit(tip, tip.get_rect(center=(cx, 170)))
        surface.blit(nx, nx.get_rect(center=(cx, 210)))
