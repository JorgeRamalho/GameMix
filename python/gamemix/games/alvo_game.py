from __future__ import annotations

import math

import pygame

from gamemix import theme
from gamemix.games.base import BaseGame


class AlvoGame(BaseGame):
    id = "alvo"
    title = "Tiro ao alvo"
    goal = "Mirar e acertar as estrelas"
    emoji = "🎯"
    accent = theme.PALETTE.coral

    def setup_phase(self, phase_index: int) -> None:
        self.hits_goal = min(2 + phase_index, 8)
        self.hits = 0
        self.spots = [
            (self.rng.uniform(0.25, 0.75), self.rng.uniform(0.3, 0.65))
            for _ in range(self.hits_goal)
        ]
        self.index = 0
        self.wobble = 3 + phase_index
        self.drift = min((phase_index // 2) * 2, 8)
        self._time = 0.0
        self._build_shot_button()

    def _build_shot_button(self) -> None:
        self._buttons.clear()
        w, h = self.app.screen.get_width(), self.app.screen.get_height()
        area = pygame.Rect(w // 2 - 180, 180, 360, 360)
        self.target_area = area
        self.star_rect = pygame.Rect(0, 0, 72, 72)
        self._place_star()
        self.add_button(self.star_rect, "⭐", self._hit, accent=theme.PALETTE.marker)

    def _place_star(self) -> None:
        spot = self.spots[self.index]
        ax, ay = self.target_area.center
        rx = self.target_area.width * 0.42
        ry = self.target_area.height * 0.42
        cx = int(ax + (spot[0] - 0.5) * rx * 2)
        cy = int(ay + (spot[1] - 0.5) * ry * 2)
        self.star_rect.center = (cx, cy)

    def _hit(self) -> None:
        if self.won:
            return
        self.hits += 1
        self.app.sounds.success()
        self.feedback("Acertou!" if self.hits < self.hits_goal else "No alvo!", "ok", 600)
        if self.hits >= self.hits_goal:
            self.complete_phase("Todas as estrelas no centro!")
            return
        self.index += 1
        self._place_star()
        self._buttons[0].rect = self.star_rect

    def update(self, dt: float) -> None:
        self._time += dt * 1000
        if not self._buttons:
            return
        bob = math.sin(self._time / 280) * self.wobble
        sway = math.cos(self._time / 420) * self.drift
        base = self.star_rect.copy()
        base.x += int(sway)
        base.y += int(bob)
        self._buttons[0].rect = base

    def draw(self, surface: pygame.Surface) -> None:
        self.draw_hud(surface)
        w = surface.get_width()
        score = theme.body_font(22).render(
            f"{self.hits} de {self.hits_goal} estrelas",
            True,
            theme.PALETTE.ink,
        )
        surface.blit(score, score.get_rect(midtop=(w // 2, 118)))

        area = self.target_area
        theme.rounded_rect(surface, area, theme.PALETTE.paper, radius=180, border=4, border_color=theme.PALETTE.ink)
        for i, col in enumerate(
            (theme.PALETTE.coral, theme.PALETTE.orange, theme.PALETTE.marker, theme.PALETTE.mint)
        ):
            inset = 40 + i * 36
            r = area.inflate(-inset, -inset)
            pygame.draw.circle(surface, col, r.center, r.width // 2)
