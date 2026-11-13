from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import pygame

from gamemix import theme
from gamemix.levels import level_name


@dataclass
class Button:
    rect: pygame.Rect
    label: str
    on_click: Callable[[], None]
    bg: tuple[int, int, int] = theme.PALETTE.paper
    fg: tuple[int, int, int] = theme.PALETTE.ink
    accent: tuple[int, int, int] = theme.PALETTE.marker
    enabled: bool = True
    hovered: bool = False

    def contains(self, pos: tuple[int, int]) -> bool:
        return self.enabled and self.rect.collidepoint(pos)

    def handle_event(self, event: pygame.event.Event) -> bool:
        if not self.enabled:
            return False
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.on_click()
                return True
        return False

    def draw(self, surface: pygame.Surface) -> None:
        shadow = self.rect.move(0, 5)
        theme.rounded_rect(surface, shadow, theme.PALETTE.ink, radius=18)
        fill = self.accent if self.hovered and self.enabled else self.bg
        theme.rounded_rect(
            surface,
            self.rect,
            fill,
            radius=18,
            border=3,
            border_color=theme.PALETTE.ink,
        )
        font = theme.body_font(max(18, min(28, self.rect.height // 3)))
        text = font.render(self.label, True, self.fg)
        surface.blit(text, text.get_rect(center=self.rect.center))


def draw_header(
    surface: pygame.Surface,
    stars: int,
    sound_on: bool,
    back_rect: pygame.Rect | None = None,
) -> pygame.Rect:
    bar = pygame.Rect(0, 0, surface.get_width(), 72)
    theme.rounded_rect(surface, bar, theme.PALETTE.marker, radius=0)
    pygame.draw.rect(surface, theme.PALETTE.ink, pygame.Rect(0, bar.bottom - 4, bar.width, 4))

    brand = theme.display_font(32).render("🎮 GameMix", True, theme.PALETTE.ink)
    surface.blit(brand, (24, 18))

    pill = pygame.Rect(surface.get_width() - 220, 14, 196, 44)
    theme.rounded_rect(surface, pill, theme.PALETTE.paper, radius=22, border=3, border_color=theme.PALETTE.ink)
    star_txt = theme.body_font(22).render(f"⭐ {stars} estrelas", True, theme.PALETTE.ink)
    surface.blit(star_txt, star_txt.get_rect(center=pill.center))

    snd = pygame.Rect(24, bar.bottom + 8, 140, 40) if back_rect is None else back_rect
    return snd


def draw_phase_banner(
    surface: pygame.Surface,
    phase_index: int,
    total: int,
    y: int = 88,
) -> int:
    w = surface.get_width()
    pad = 24
    name = level_name(phase_index)
    line = theme.body_font(20).render(
        f"Fase {phase_index + 1} de {total}  ·  {name}",
        True,
        theme.PALETTE.ink_soft,
    )
    surface.blit(line, (pad, y))

    bar_y = y + 32
    bar = pygame.Rect(pad, bar_y, w - pad * 2, 14)
    theme.rounded_rect(surface, bar, theme.PALETTE.paper, radius=8, border=2, border_color=theme.PALETTE.ink)
    pct = (phase_index + 1) / total
    fill = bar.inflate(-4, -4)
    fill.width = max(8, int(fill.width * pct))
    theme.rounded_rect(surface, fill, theme.PALETTE.mint, radius=6)
    return bar_y + 24


def draw_feedback(surface: pygame.Surface, message: str, kind: str, until_ms: int, now: int) -> None:
    if until_ms <= now or not message:
        return
    colors = {
        "ok": theme.PALETTE.mint,
        "bad": theme.PALETTE.coral,
        "info": theme.PALETTE.sky,
    }
    bg = colors.get(kind, theme.PALETTE.marker)
    font = theme.display_font(26)
    text = font.render(message, True, theme.PALETTE.ink)
    box = text.get_rect()
    box.inflate_ip(40, 24)
    box.midbottom = (surface.get_width() // 2, surface.get_height() - 32)
    theme.rounded_rect(surface, box.move(0, 4), theme.PALETTE.ink, radius=20)
    theme.rounded_rect(surface, box, bg, radius=20, border=3, border_color=theme.PALETTE.ink)
    surface.blit(text, text.get_rect(center=box.center))


@dataclass
class GameCardMeta:
    game_id: str
    title: str
    goal: str
    emoji: str
    accent: tuple[int, int, int]


def draw_game_card(surface: pygame.Surface, meta: GameCardMeta, rect: pygame.Rect, hovered: bool) -> None:
    shadow = rect.move(0, 6)
    theme.rounded_rect(surface, shadow, theme.PALETTE.ink, radius=24)
    fill = theme.PALETTE.paper if not hovered else theme.PALETTE.cream
    theme.rounded_rect(surface, rect, fill, radius=24, border=4, border_color=theme.PALETTE.ink)

    accent_bar = pygame.Rect(rect.x + 4, rect.y + 4, rect.width - 8, 56)
    theme.rounded_rect(surface, accent_bar, meta.accent, radius=20)
    emoji = theme.display_font(36).render(meta.emoji, True, theme.PALETTE.ink)
    surface.blit(emoji, (rect.x + 16, rect.y + 10))

    title = theme.display_font(22).render(meta.title, True, theme.PALETTE.ink)
    surface.blit(title, (rect.x + 64, rect.y + 18))

    goal_font = theme.body_font(16)
    goal = goal_font.render(meta.goal, True, theme.PALETTE.ink_soft)
    surface.blit(goal, goal.get_rect(midtop=(rect.centerx, rect.y + 72)).move(0, 0))
