"""ASCII gallows — one frame per wrong guess (0–6)."""

from __future__ import annotations

# Frames indexed by number of wrong guesses (0 .. 6)
FRAMES: tuple[str, ...] = (
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
)


def gallows(wrong_count: int) -> str:
    i = max(0, min(wrong_count, len(FRAMES) - 1))
    return FRAMES[i].strip("\n")
