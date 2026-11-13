from __future__ import annotations

import pygame

from gamemix import theme
from gamemix.games.base import BaseGame


class SemaforoGame(BaseGame):
    id = "semaforo"
    title = "Semáforo"
    goal = "Pare no vermelho, vá no verde"
    emoji = "🚦"
    accent = theme.PALETTE.mint

    def setup_phase(self, phase_index: int) -> None:
        self.rounds = min(3 + phase_index, 12)
        self.done = 0
        self.state = "red"
        self._timer = 0.0
        self._green_in = self.rng.uniform(1.2, 2.5)
        self._buttons.clear()
        w = self.app.screen.get_width()
        self.add_button(
            pygame.Rect(w // 2 - 100, self.app.screen.get_height() - 100, 200, 56),
            "Andar!",
            self._go,
            accent=theme.PALETTE.marker,
        )

    def _go(self) -> None:
        if self.won:
            return
        if self.state == "green":
            self.done += 1
            self.app.sounds.success()
            if self.done >= self.rounds:
                self.complete_phase("Semáforo dominado!")
            else:
                self.state = "red"
                self._green_in = self.rng.uniform(1.0, 2.2)
                self._timer = 0.0
        else:
            self.feedback("Espere o verde!", "bad", 800)
            self.app.sounds.error()

    def update(self, dt: float) -> None:
        if self.state == "red":
            self._timer += dt
            if self._timer >= self._green_in:
                self.state = "green"
                self.feedback("Verde! Pode ir.", "ok", 600)

    def draw(self, surface: pygame.Surface) -> None:
        self.draw_hud(surface)
        cx = surface.get_width() // 2
        box = pygame.Rect(cx - 50, 200, 100, 260)
        theme.rounded_rect(surface, box, theme.PALETTE.ink, radius=20)
        lights = [
            (theme.PALETTE.coral if self.state == "red" else (80, 80, 80), 230),
            (theme.PALETTE.marker if self.state != "green" else (80, 80, 80), 330),
            (theme.PALETTE.mint if self.state == "green" else (80, 80, 80), 430),
        ]
        for col, y in lights:
            pygame.draw.circle(surface, col, (cx, y), 36)
            pygame.draw.circle(surface, theme.PALETTE.paper, (cx, y), 36, 3)
        prog = theme.body_font(22).render(f"{self.done} de {self.rounds} verdes", True, theme.PALETTE.ink)
        surface.blit(prog, prog.get_rect(midtop=(cx, 160)))
