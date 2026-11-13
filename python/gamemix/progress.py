from __future__ import annotations

import json
from pathlib import Path

STORE_KEY = "gamemix-progress-python-v1"


def _store_path() -> Path:
    base = Path.home() / ".gamemix"
    base.mkdir(parents=True, exist_ok=True)
    return base / "progress.json"


def load_stars() -> int:
    path = _store_path()
    if not path.is_file():
        return 0
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return int(data.get("stars", 0))
    except (json.JSONDecodeError, OSError, TypeError, ValueError):
        return 0


def add_stars(amount: int) -> int:
    total = load_stars() + max(0, amount)
    path = _store_path()
    try:
        path.write_text(json.dumps({"stars": total}, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass
    return total
