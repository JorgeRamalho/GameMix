from __future__ import annotations

import random
from typing import Sequence, TypeVar

T = TypeVar("T")


def create_seeded_random(seed: int) -> random.Random:
    return random.Random(seed & 0xFFFFFFFF)


def shuffle(items: Sequence[T], rng: random.Random | None = None) -> list[T]:
    out = list(items)
    r = rng or random.Random()
    r.shuffle(out)
    return out


def pick_unique(pool: Sequence[T], count: int, rng: random.Random) -> list[T]:
    if count >= len(pool):
        return shuffle(pool, rng)
    return rng.sample(list(pool), count)
