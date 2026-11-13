from __future__ import annotations

import pygame

from gamemix import theme
from gamemix.games.base import BaseGame


class StubGame(BaseGame):
    """Placeholder para jogos ainda em portação da versão web."""

    stub = True

    def setup_phase(self, phase_index: int) -> None:
        w = self.app.screen.get_width()
        self.add_button(
            pygame.Rect(w // 2 - 120, self.app.screen.get_height() - 88, 240, 52),
            "Voltar ao menu",
            self.app.go_home,
            accent=theme.PALETTE.marker,
        )

    def draw(self, surface: pygame.Surface) -> None:
        self.draw_hud(surface)
        cx = surface.get_width() // 2
        cy = surface.get_height() // 2
        title = theme.display_font(40).render(f"{self.emoji} {self.title}", True, theme.PALETTE.ink)
        surface.blit(title, title.get_rect(center=(cx, cy - 60)))
        body = theme.body_font(22).render(
            "Em breve na versão Python — já disponíveis: Snake, Tetris, Memória, Matemática, Alvo e mais.",
            True,
            theme.PALETTE.ink_soft,
        )
        surface.blit(body, body.get_rect(center=(cx, cy + 8)))
