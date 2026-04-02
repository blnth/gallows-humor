"""Word pools by category (lowercase, a-z only for simplicity)."""

from __future__ import annotations

import random
from typing import Sequence

PROGRAMMING: tuple[str, ...] = (
    "algorithm",
    "breakpoint",
    "callback",
    "debugger",
    "exception",
    "framework",
    "hashmap",
    "immutable",
    "javascript",
    "kubernetes",
    "lambda",
    "namespace",
    "overflow",
    "python",
    "recursion",
    "refactor",
    "singleton",
    "typescript",
    "unicode",
    "variable",
)

GENERAL: tuple[str, ...] = (
    "adventure",
    "balloon",
    "carousel",
    "dinosaur",
    "eclipse",
    "festival",
    "galaxy",
    "harmony",
    "illusion",
    "jigsaw",
    "kangaroo",
    "lighthouse",
    "melody",
    "notebook",
    "octopus",
    "parachute",
    "quicksand",
    "rainbow",
    "symphony",
    "treasure",
)

CATEGORIES: dict[str, Sequence[str]] = {
    "code": PROGRAMMING,
    "mix": GENERAL + PROGRAMMING,
    "words": GENERAL,
}


def pick_word(category: str) -> str:
    pool = CATEGORIES.get(category, CATEGORIES["mix"])
    return random.choice(tuple(pool))
