from __future__ import annotations

import pygame

from gamemix import theme
from gamemix.arcade import tetris_engine as te
from gamemix.games.base import BaseGame

CELL = 28
LINES_PER_PHASE = 3
DROP_MS = 700


class TetrisGame(BaseGame):
    id = "tetris"
    title = "Tetris"
    goal = "10 fases — complete 3 linhas"
    emoji = "🧩"
    accent = theme.PALETTE.grape

    def setup_phase(self, phase_index: int) -> None:
        self.board = te.empty_board()
        self.lines_goal = LINES_PER_PHASE
        self.lines_cleared = 0
        self.kind, self.px, self.py, self.rot = te.spawn_piece(self.rng)
        self._drop_accum = 0.0
        self.alive_piece = True
        self._buttons.clear()
        w = self.app.screen.get_width()
        y = self.app.screen.get_height() - 88
        specs = [
            ("◀", lambda: self._nudge(-1, 0), 0),
            ("↻", self._rotate, 1),
            ("▼", lambda: self._nudge(0, 1), 2),
            ("▶", lambda: self._nudge(1, 0), 3),
        ]
        bw = 72
        x0 = w // 2 - (len(specs) * bw + 36) // 2
        for i, (label, fn, _) in enumerate(specs):
            self.add_button(pygame.Rect(x0 + i * (bw + 12), y, bw, 52), label, fn, accent=theme.PALETTE.marker)

    def _nudge(self, dx: int, dy: int) -> None:
        if not self.alive_piece or self.won:
            return
        nx, ny = self.px + dx, self.py + dy
        if te.can_place(self.board, self.kind, nx, ny, self.rot):
            self.px, self.py = nx, ny
        elif dy > 0:
            self._lock()
        if dy > 0:
            self._drop_accum = 0

    def _rotate(self) -> None:
        if not self.alive_piece:
            return
        nr = self.rot + 1
        if te.can_place(self.board, self.kind, self.px, self.py, nr):
            self.rot = nr

    def _lock(self) -> None:
        te.lock_piece(self.board, self.kind, self.px, self.py, self.rot)
        gained = te.clear_lines(self.board)
        self.lines_cleared += gained
        if gained:
            self.app.sounds.success()
        if self.lines_cleared >= self.lines_goal:
            self.complete_phase("Linhas limpas!")
            return
        self.kind, self.px, self.py, self.rot = te.spawn_piece(self.rng)
        if not te.can_place(self.board, self.kind, self.px, self.py, self.rot):
            self.feedback("Grade cheia — tentando de novo.", "bad", 800)
            self.setup_phase(self.phase_index)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                self._nudge(-1, 0)
            elif event.key == pygame.K_RIGHT:
                self._nudge(1, 0)
            elif event.key == pygame.K_DOWN:
                self._nudge(0, 1)
            elif event.key in (pygame.K_UP, pygame.K_x):
                self._rotate()
        super().handle_event(event)

    def update(self, dt: float) -> None:
        if not self.alive_piece or self.won:
            return
        self._drop_accum += dt * 1000
        if self._drop_accum >= DROP_MS:
            self._drop_accum = 0
            self._nudge(0, 1)

    def draw(self, surface: pygame.Surface) -> None:
        self.draw_hud(surface)
        ox = surface.get_width() // 2 - (te.COLS * CELL) // 2
        oy = 130
        frame = pygame.Rect(ox - 8, oy - 8, te.COLS * CELL + 16, te.ROWS * CELL + 16)
        theme.rounded_rect(surface, frame, theme.PALETTE.paper, radius=16, border=4, border_color=theme.PALETTE.ink)

        for y in range(te.ROWS):
            for x in range(te.COLS):
                r = pygame.Rect(ox + x * CELL, oy + y * CELL, CELL, CELL)
                pygame.draw.rect(surface, theme.PALETTE.cream, r)
                kind = self.board[y][x]
                if kind:
                    inner = r.inflate(-4, -4)
                    theme.rounded_rect(surface, inner, te.COLORS[kind], radius=6, border=2, border_color=theme.PALETTE.ink)

        if self.alive_piece:
            for x, y in te.piece_cells(self.kind, self.px, self.py, self.rot):
                if y < 0:
                    continue
                r = pygame.Rect(ox + x * CELL + 2, oy + y * CELL + 2, CELL - 4, CELL - 4)
                theme.rounded_rect(surface, r, te.COLORS[self.kind], radius=6, border=2, border_color=theme.PALETTE.ink)

        info = theme.body_font(20).render(
            f"{self.lines_cleared} de {self.lines_goal} linhas",
            True,
            theme.PALETTE.ink,
        )
        surface.blit(info, info.get_rect(midtop=(surface.get_width() // 2, oy - 28)))
