from __future__ import annotations

from dataclasses import dataclass

import pygame

from gamemix import theme
from gamemix.games.base import BaseGame
from gamemix.rng import shuffle

FACES = (
    ("estrela", "Estrela", "⭐"),
    ("maca", "Maçã", "🍎"),
    ("peixe", "Peixe", "🐟"),
    ("sol", "Sol", "☀️"),
    ("pato", "Pato", "🦆"),
    ("vaca", "Vaca", "🐄"),
    ("porco", "Porco", "🐷"),
    ("bola", "Bola", "⚽"),
    ("flor", "Flor", "🌸"),
    ("passaro", "Pássaro", "🐦"),
    ("cachorro", "Cachorro", "🐶"),
    ("gato", "Gato", "🐱"),
    ("borboleta", "Borboleta", "🦋"),
    ("nuvem", "Nuvem", "☁️"),
    ("gota", "Gota", "💧"),
)


@dataclass
class Card:
    pair_id: str
    label: str
    emoji: str
    face_up: bool = False
    matched: bool = False


class MemoriaGame(BaseGame):
    id = "memoria"
    title = "Memória"
    goal = "10 fases — achar pares"
    emoji = "🃏"
    accent = theme.PALETTE.grape

    def setup_phase(self, phase_index: int) -> None:
        pairs = min(2 + phase_index, len(FACES))
        pool = shuffle(FACES, self.rng)[:pairs]
        deck_ids = shuffle([p[0] for p in pool for _ in range(2)], self.rng)
        lookup = {p[0]: p for p in FACES}
        self.cards: list[Card] = []
        for pid in deck_ids:
            label, _, emoji = lookup[pid][0], lookup[pid][1], lookup[pid][2]
            self.cards.append(Card(pid, label, emoji))
        self.first_pick: int | None = None
        self.locked = False
        self._reveal_until = 0
        self._layout()

    def _layout(self) -> None:
        self._buttons.clear()
        n = len(self.cards)
        cols = 2 if n <= 4 else 4 if n <= 12 else 5
        rows = (n + cols - 1) // cols
        w = self.app.screen.get_width()
        card_w, card_h = 120, 140
        gap = 12
        grid_w = cols * card_w + (cols - 1) * gap
        start_x = (w - grid_w) // 2
        start_y = 150
        self._card_rects: list[pygame.Rect] = []
        for i, card in enumerate(self.cards):
            c = i % cols
            r = i // cols
            rect = pygame.Rect(start_x + c * (card_w + gap), start_y + r * (card_h + gap), card_w, card_h)
            self._card_rects.append(rect)
            card.rect = rect  # type: ignore[attr-defined]

    def _flip(self, index: int) -> None:
        if self.locked or self.won:
            return
        card = self.cards[index]
        if card.matched or card.face_up:
            return
        card.face_up = True
        if self.first_pick is None:
            self.first_pick = index
            return
        other = self.cards[self.first_pick]
        if other.pair_id == card.pair_id:
            other.matched = True
            card.matched = True
            self.first_pick = None
            self.app.sounds.success()
            if all(c.matched for c in self.cards):
                self.complete_phase("Memória afiada!")
        else:
            self.locked = True
            self.app.sounds.error()
            self._reveal_until = pygame.time.get_ticks() + 700
            pygame.time.set_timer(pygame.USEREVENT + 18, 700, loops=1)
            self._pending_hide = (self.first_pick, index)
            self.first_pick = None

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.USEREVENT + 18:
            i, j = getattr(self, "_pending_hide", (None, None))
            if i is not None and j is not None:
                self.cards[i].face_up = False
                self.cards[j].face_up = False
            self.locked = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not self.locked:
            for i, rect in enumerate(self._card_rects):
                if rect.collidepoint(event.pos):
                    self._flip(i)
                    break
        super().handle_event(event)

    def draw(self, surface: pygame.Surface) -> None:
        self.draw_hud(surface)
        for card in self.cards:
            rect: pygame.Rect = card.rect  # type: ignore[attr-defined]
            if card.matched:
                theme.rounded_rect(surface, rect, theme.PALETTE.mint, radius=16, border=3, border_color=theme.PALETTE.ink)
            elif card.face_up:
                theme.rounded_rect(surface, rect, theme.PALETTE.paper, radius=16, border=3, border_color=theme.PALETTE.ink)
                em = theme.display_font(48).render(card.emoji, True, theme.PALETTE.ink)
                surface.blit(em, em.get_rect(center=rect.center))
            else:
                theme.rounded_rect(surface, rect, theme.PALETTE.sky, radius=16, border=3, border_color=theme.PALETTE.ink)
                q = theme.display_font(36).render("?", True, theme.PALETTE.paper)
                surface.blit(q, q.get_rect(center=rect.center))
