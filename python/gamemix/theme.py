"""Identidade visual alinhada ao GameMix web (css/gamemix.css)."""
from __future__ import annotations

from dataclasses import dataclass

import pygame


@dataclass(frozen=True)
class Palette:
    ink: tuple[int, int, int] = (43, 42, 74)
    ink_soft: tuple[int, int, int] = (69, 63, 102)
    cream: tuple[int, int, int] = (255, 248, 231)
    paper: tuple[int, int, int] = (255, 255, 255)
    marker: tuple[int, int, int] = (255, 225, 74)
    marker_deep: tuple[int, int, int] = (240, 196, 0)
    coral: tuple[int, int, int] = (255, 93, 115)
    sky: tuple[int, int, int] = (77, 171, 247)
    mint: tuple[int, int, int] = (61, 206, 139)
    grape: tuple[int, int, int] = (151, 117, 250)
    orange: tuple[int, int, int] = (255, 138, 30)


PALETTE = Palette()

WINDOW_TITLE = "GameMix — jogos infantis"
DEFAULT_SIZE = (1280, 720)
MIN_SIZE = (960, 540)
FPS = 60
PHASE_COUNT = 10

_DISPLAY_FONTS: tuple[str, ...] = (
    "fredoka",
    "fredoka one",
    "segoe ui",
    "trebuchet ms",
    "arial",
)
_BODY_FONTS: tuple[str, ...] = ("nunito", "segoe ui", "trebuchet ms", "arial")


def _pick_font(candidates: tuple[str, ...], size: int, bold: bool = False) -> pygame.font.Font:
    for name in candidates:
        path = pygame.font.match_font(name, bold=bold)
        if path:
            return pygame.font.Font(path, size)
    return pygame.font.Font(None, size)


def display_font(size: int, bold: bool = True) -> pygame.font.Font:
    return _pick_font(_DISPLAY_FONTS, size, bold=bold)


def body_font(size: int, bold: bool = True) -> pygame.font.Font:
    return _pick_font(_BODY_FONTS, size, bold=bold)


def draw_soft_background(surface: pygame.Surface) -> None:
    surface.fill(PALETTE.cream)
    w, h = surface.get_size()
    blobs = [
        (int(w * 0.08), int(h * 0.05), 88, (255, 225, 74, 90)),
        (w - 20, int(h * 0.06), 120, (77, 171, 247, 70)),
        (w - 30, h - 80, 110, (255, 93, 115, 50)),
        (20, h - 60, 120, (61, 206, 139, 55)),
    ]
    for cx, cy, radius, rgba in blobs:
        blob = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(blob, rgba, (radius, radius), radius)
        surface.blit(blob, (cx - radius, cy - radius))


def rounded_rect(
    surface: pygame.Surface,
    rect: pygame.Rect,
    color: tuple[int, int, int],
    radius: int = 20,
    border: int = 0,
    border_color: tuple[int, int, int] | None = None,
) -> None:
    if border and border_color:
        pygame.draw.rect(surface, border_color, rect, border_radius=radius)
        inner = rect.inflate(-border * 2, -border * 2)
        pygame.draw.rect(surface, color, inner, border_radius=max(0, radius - border))
    else:
        pygame.draw.rect(surface, color, rect, border_radius=radius)
