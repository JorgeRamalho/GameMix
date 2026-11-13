"""Motor Tetris simplificado (espelha js/lib/arcade/tetrisEngine.js)."""
from __future__ import annotations

import random
from typing import Iterable

COLS = 10
ROWS = 18

SHAPES: dict[str, list[tuple[int, int]]] = {
    "I": [(0, 0), (1, 0), (2, 0), (3, 0)],
    "O": [(0, 0), (1, 0), (0, 1), (1, 1)],
    "T": [(1, 0), (0, 1), (1, 1), (2, 1)],
    "S": [(1, 0), (2, 0), (0, 1), (1, 1)],
    "Z": [(0, 0), (1, 0), (1, 1), (2, 1)],
    "J": [(0, 0), (0, 1), (1, 1), (2, 1)],
    "L": [(2, 0), (0, 1), (1, 1), (2, 1)],
}

PIECE_TYPES = ["I", "O", "T", "S", "Z", "J", "L"]

COLORS = {
    "I": (61, 232, 255),
    "O": (255, 225, 74),
    "T": (155, 107, 255),
    "S": (60, 206, 110),
    "Z": (255, 77, 77),
    "J": (61, 139, 253),
    "L": (255, 138, 30),
}


def empty_board() -> list[list[str | None]]:
    return [[None for _ in range(COLS)] for _ in range(ROWS)]


def rotate_cells(cells: list[tuple[int, int]]) -> list[tuple[int, int]]:
    max_x = max(x for x, _ in cells)
    max_y = max(y for _, y in cells)
    size = max(max_x, max_y) + 1
    rotated = [(size - 1 - y, x) for x, y in cells]
    min_x = min(x for x, _ in rotated)
    min_y = min(y for _, y in rotated)
    return [(x - min_x, y - min_y) for x, y in rotated]


def piece_cells(kind: str, px: int, py: int, rot: int) -> list[tuple[int, int]]:
    cells = SHAPES[kind][:]
    for _ in range(rot % 4):
        if kind == "O":
            break
        cells = rotate_cells(cells)
    return [(px + x, py + y) for x, y in cells]


def can_place(board: list[list[str | None]], kind: str, px: int, py: int, rot: int) -> bool:
    for x, y in piece_cells(kind, px, py, rot):
        if x < 0 or x >= COLS or y >= ROWS:
            return False
        if y >= 0 and board[y][x]:
            return False
    return True


def lock_piece(board: list[list[str | None]], kind: str, px: int, py: int, rot: int) -> None:
    for x, y in piece_cells(kind, px, py, rot):
        if y >= 0:
            board[y][x] = kind


def clear_lines(board: list[list[str | None]]) -> int:
    cleared = 0
    new_rows: list[list[str | None]] = []
    for row in board:
        if all(cell for cell in row):
            cleared += 1
        else:
            new_rows.append(row)
    while len(new_rows) < ROWS:
        new_rows.insert(0, [None for _ in range(COLS)])
    board[:] = new_rows
    return cleared


def spawn_piece(rng: random.Random) -> tuple[str, int, int, int]:
    kind = rng.choice(PIECE_TYPES)
    rot = 0
    px, py = COLS // 2 - 1, 0
    if not can_place(empty_board(), kind, px, py, rot):
        px, py = COLS // 2 - 2, 0
    return kind, px, py, rot
