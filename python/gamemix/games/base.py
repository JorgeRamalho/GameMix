from __future__ import annotations

import random
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Callable

import pygame

from gamemix import progress, theme
from gamemix.levels import level_name
from gamemix.ui import Button, draw_feedback, draw_phase_banner

if TYPE_CHECKING:
    from gamemix.app import GameMixApp


class BaseGame(ABC):
    id: str
    title: str
    goal: str
    emoji: str
    accent: tuple[int, int, int] = theme.PALETTE.sky
    stub: bool = False

    def __init__(self, app: GameMixApp) -> None:
        self.app = app
        self.rng = random.Random()
        self.phase_index = 0
        self.total_phases = theme.PHASE_COUNT
        self.won = False
        self.alive = True
        self.feedback_msg = ""
        self.feedback_kind = "info"
        self.feedback_until = 0
        self._buttons: list[Button] = []

    def on_enter(self) -> None:
        self.phase_index = 0
        self.won = False
        self.alive = True
        self.rng = random.Random(self.app.session_seed ^ hash(self.id))
        self.start_phase(0)

    def on_exit(self) -> None:
        self.alive = False

    def start_phase(self, index: int) -> None:
        self.phase_index = index
        self._buttons.clear()
        self.setup_phase(index)

    @abstractmethod
    def setup_phase(self, phase_index: int) -> None:
        ...

    def complete_phase(self, win_message: str | None = None) -> None:
        stars = 1 + (self.phase_index // 3)
        self.app.stars = progress.add_stars(stars)
        self.app.sounds.success()
        if self.phase_index >= self.total_phases - 1:
            self.won = True
            self.feedback(win_message or "Você venceu!", "ok", 4000)
            self.app.sounds.win()
            return
        nxt = level_name(self.phase_index + 1)
        self.feedback(f"Fase {self.phase_index + 1} feita! Agora: {nxt}.", "ok", 900)
        pygame.time.set_timer(self._phase_timer_id(), 900, loops=1)

    def _phase_timer_id(self) -> int:
        return pygame.USEREVENT + 17

    def handle_phase_timer(self) -> None:
        if self.won:
            return
        self.start_phase(self.phase_index + 1)

    def feedback(self, msg: str, kind: str = "info", ms: int = 1200) -> None:
        self.feedback_msg = msg
        self.feedback_kind = kind
        self.feedback_until = pygame.time.get_ticks() + ms

    def add_button(self, rect: pygame.Rect, label: str, on_click: Callable[[], None], **kw) -> Button:
        btn = Button(rect, label, on_click, **kw)
        self._buttons.append(btn)
        return btn

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.app.go_home()
            return
        if event.type == self._phase_timer_id():
            self.handle_phase_timer()
            return
        for btn in self._buttons:
            if btn.handle_event(event):
                return

    def update(self, dt: float) -> None:
        pass

    def draw_hud(self, surface: pygame.Surface) -> None:
        draw_phase_banner(surface, self.phase_index, self.total_phases)
        now = pygame.time.get_ticks()
        draw_feedback(surface, self.feedback_msg, self.feedback_kind, self.feedback_until, now)
        for btn in self._buttons:
            btn.draw(surface)
        if self.won:
            overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
            overlay.fill((255, 248, 231, 200))
            surface.blit(overlay, (0, 0))
            msg = theme.display_font(36).render("🏆 Campanha completa!", True, theme.PALETTE.ink)
            tip = theme.body_font(22).render("ESC ou Voltar para o menu", True, theme.PALETTE.ink_soft)
            surface.blit(msg, msg.get_rect(center=(surface.get_width() // 2, surface.get_height() // 2 - 20)))
            surface.blit(tip, tip.get_rect(center=(surface.get_width() // 2, surface.get_height() // 2 + 36)))

    @abstractmethod
    def draw(self, surface: pygame.Surface) -> None:
        ...
