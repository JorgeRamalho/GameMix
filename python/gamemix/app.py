from __future__ import annotations

import random

import pygame

from gamemix import progress, theme
from gamemix.games.base import BaseGame
from gamemix.games.registry import GAME_CARDS, create_game
from gamemix.sounds import SoundBank
from gamemix.theme import draw_soft_background
from gamemix.ui import Button, GameCardMeta, draw_game_card, draw_header


class GameMixApp:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption(theme.WINDOW_TITLE)
        self.screen = pygame.display.set_mode(theme.DEFAULT_SIZE, pygame.RESIZABLE)
        self.clock = pygame.time.Clock()
        self.stars = progress.load_stars()
        self.sound_on = True
        self.sounds = SoundBank()
        self.session_seed = random.randint(0, 2**30)
        self.mode: str = "home"
        self.active_game: BaseGame | None = None
        self.scroll_y = 0
        self._card_rects: list[tuple[pygame.Rect, GameCardMeta]] = []
        self._hover_id: str | None = None
        self.back_btn = Button(
            pygame.Rect(24, 80, 120, 40),
            "← Voltar",
            self.go_home,
            accent=theme.PALETTE.paper,
        )
        self.sound_btn = Button(
            pygame.Rect(self.screen.get_width() - 360, 14, 100, 44),
            "Som ON",
            self._toggle_sound,
            accent=theme.PALETTE.paper,
        )

    def _toggle_sound(self) -> None:
        self.sound_on = not self.sound_on
        self.sounds.enabled = self.sound_on
        self.sound_btn.label = "Som ON" if self.sound_on else "Som OFF"

    def go_home(self) -> None:
        if self.active_game:
            self.active_game.on_exit()
            self.active_game = None
        self.mode = "home"
        pygame.event.set_grab(False)

    def start_game(self, game_id: str) -> None:
        self.active_game = create_game(game_id, self)
        self.active_game.on_enter()
        self.mode = "play"
        self.sound_btn.label = "Som ON" if self.sound_on else "Som OFF"

    def _layout_cards(self) -> None:
        self._card_rects.clear()
        w = self.screen.get_width()
        cols = 3 if w >= 1100 else 2 if w >= 720 else 1
        pad = 24
        card_w = (w - pad * (cols + 1)) // cols
        card_h = 128
        x0 = pad
        y = 140 - self.scroll_y
        for i, meta in enumerate(GAME_CARDS):
            c = i % cols
            r = i // cols
            if c == 0 and i > 0:
                y = 140 - self.scroll_y + r * (card_h + pad)
            x = x0 + c * (card_w + pad)
            rect = pygame.Rect(x, y if c == 0 else 140 - self.scroll_y + r * (card_h + pad), card_w, card_h)
            self._card_rects.append((rect, meta))

    def _max_scroll(self) -> int:
        if not self._card_rects:
            return 0
        bottom = max(r.bottom for r, _ in self._card_rects)
        return max(0, bottom - self.screen.get_height() + 80)

    def run(self) -> None:
        running = True
        while running:
            dt = self.clock.tick(theme.FPS) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    continue
                if event.type == pygame.VIDEORESIZE:
                    self.screen = pygame.display.set_mode(event.size, pygame.RESIZABLE)
                self._dispatch(event)

            if self.mode == "play" and self.active_game:
                self.active_game.update(dt)

            draw_soft_background(self.screen)
            if self.mode == "home":
                self._draw_home()
            elif self.active_game:
                self.active_game.draw(self.screen)
                self.back_btn.draw(self.screen)
                self.sound_btn.draw(self.screen)

            pygame.display.flip()

        if self.active_game:
            self.active_game.on_exit()
        pygame.quit()

    def _dispatch(self, event: pygame.event.Event) -> None:
        if self.mode == "home":
            if event.type == pygame.MOUSEWHEEL:
                self.scroll_y = max(0, min(self._max_scroll(), self.scroll_y - event.y * 40))
                self._layout_cards()
            elif event.type == pygame.MOUSEMOTION:
                self._hover_id = None
                for rect, meta in self._card_rects:
                    if rect.collidepoint(event.pos):
                        self._hover_id = meta.game_id
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for rect, meta in self._card_rects:
                    if rect.collidepoint(event.pos):
                        self.start_game(meta.game_id)
                        break
            self.sound_btn.handle_event(event)
        else:
            self.back_btn.handle_event(event)
            self.sound_btn.handle_event(event)
            if self.active_game:
                self.active_game.handle_event(event)

    def _draw_home(self) -> None:
        draw_header(self.screen, self.stars, self.sound_on)
        self._layout_cards()
        title = theme.display_font(30).render("Escolha um jogo", True, theme.PALETTE.ink)
        self.screen.blit(title, (24, 92))
        self.sound_btn.draw(self.screen)
        for rect, meta in self._card_rects:
            if rect.bottom < 72 or rect.top > self.screen.get_height():
                continue
            draw_game_card(self.screen, meta, rect, self._hover_id == meta.game_id)
