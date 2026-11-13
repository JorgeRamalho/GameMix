from __future__ import annotations

from dataclasses import dataclass

import pygame

from gamemix import theme
from gamemix.games.base import BaseGame

COLS = 16
ROWS = 16
CELL = 28
FOODS_PER_PHASE = [3 + i for i in range(10)]
STEP_MS = [360, 330, 300, 280, 260, 240, 220, 200, 185, 170]

DIRS = {
    pygame.K_UP: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_RIGHT: (1, 0),
}


@dataclass
class Point:
    x: int
    y: int


class SnakeGame(BaseGame):
    id = "snake"
    title = "Snake"
    goal = "10 fases — coma e cresça"
    emoji = "🐍"
    accent = theme.PALETTE.mint

    def setup_phase(self, phase_index: int) -> None:
        cx, cy = COLS // 2, ROWS // 2
        self.snake = [Point(cx, cy), Point(cx - 1, cy), Point(cx - 2, cy)]
        self.dir = (1, 0)
        self.pending_dir = self.dir
        self.food = self._spawn_food()
        self.eaten = 0
        self.goal_food = FOODS_PER_PHASE[phase_index]
        self.step_ms = STEP_MS[phase_index]
        self._accum = 0.0
        self.dead = False
        self._build_controls()

    def _spawn_food(self) -> Point:
        occupied = {(p.x, p.y) for p in self.snake}
        for _ in range(200):
            x = self.rng.randint(0, COLS - 1)
            y = self.rng.randint(0, ROWS - 1)
            if (x, y) not in occupied:
                return Point(x, y)
        return Point(0, 0)

    def _build_controls(self) -> None:
        w = self.app.screen.get_width()
        h = self.app.screen.get_height()
        base_y = h - 120
        cx = w // 2
        self.add_button(pygame.Rect(cx - 36, base_y - 56, 72, 48), "▲", lambda: self._set_dir((0, -1)))
        self.add_button(pygame.Rect(cx - 108, base_y, 72, 48), "◀", lambda: self._set_dir((-1, 0)))
        self.add_button(pygame.Rect(cx - 36, base_y, 72, 48), "▼", lambda: self._set_dir((0, 1)))
        self.add_button(pygame.Rect(cx + 36, base_y, 72, 48), "▶", lambda: self._set_dir((1, 0)))

    def _set_dir(self, d: tuple[int, int]) -> None:
        if self.dead or self.won:
            return
        ox, oy = self.dir
        if d[0] == -ox and d[1] == -oy:
            return
        self.pending_dir = d

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN and event.key in DIRS and not self.dead:
            self._set_dir(DIRS[event.key])
        super().handle_event(event)

    def update(self, dt: float) -> None:
        if self.dead or self.won:
            return
        self._accum += dt * 1000
        if self._accum < self.step_ms:
            return
        self._accum = 0
        self.dir = self.pending_dir
        head = self.snake[0]
        nx, ny = head.x + self.dir[0], head.y + self.dir[1]
        if nx < 0 or ny < 0 or nx >= COLS or ny >= ROWS or Point(nx, ny) in self.snake:
            self.dead = True
            self.feedback("Ops! Bateu na parede.", "bad", 1500)
            self.app.sounds.error()
            self.setup_phase(self.phase_index)
            return
        new_head = Point(nx, ny)
        self.snake.insert(0, new_head)
        if new_head.x == self.food.x and new_head.y == self.food.y:
            self.eaten += 1
            self.app.sounds.success()
            if self.eaten >= self.goal_food:
                self.complete_phase("Snake campeão!")
                return
            self.food = self._spawn_food()
        else:
            self.snake.pop()

    def draw(self, surface: pygame.Surface) -> None:
        self.draw_hud(surface)
        board_w = COLS * CELL
        board_h = ROWS * CELL
        ox = (surface.get_width() - board_w) // 2
        oy = 140
        board = pygame.Rect(ox - 8, oy - 8, board_w + 16, board_h + 16)
        theme.rounded_rect(surface, board, theme.PALETTE.paper, radius=16, border=4, border_color=theme.PALETTE.ink)

        score = theme.body_font(22).render(
            f"{self.eaten} de {self.goal_food} comidos",
            True,
            theme.PALETTE.ink,
        )
        surface.blit(score, score.get_rect(midtop=(surface.get_width() // 2, oy - 36)))

        for y in range(ROWS):
            for x in range(COLS):
                r = pygame.Rect(ox + x * CELL, oy + y * CELL, CELL, CELL)
                pygame.draw.rect(surface, theme.PALETTE.cream, r)

        for i, seg in enumerate(self.snake):
            r = pygame.Rect(ox + seg.x * CELL + 2, oy + seg.y * CELL + 2, CELL - 4, CELL - 4)
            color = theme.PALETTE.marker if i == 0 else theme.PALETTE.marker_deep
            theme.rounded_rect(surface, r, color, radius=8, border=2, border_color=theme.PALETTE.ink)

        fr = pygame.Rect(ox + self.food.x * CELL + 4, oy + self.food.y * CELL + 4, CELL - 8, CELL - 8)
        theme.rounded_rect(surface, fr, theme.PALETTE.coral, radius=6, border=2, border_color=theme.PALETTE.ink)
