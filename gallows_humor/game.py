"""Hangman loop, display, and CLI."""

from __future__ import annotations

import argparse
import random
import sys
from typing import Final

from gallows_humor.art import gallows
from gallows_humor.words import CATEGORIES, pick_word

MAX_WRONG: Final[int] = 6

WIN_LINES: tuple[str, ...] = (
    "You escaped the gallows. The compiler is pleased.",
    "Victory! Your vocabulary import succeeded.",
    "Nice save — no stack trace this time.",
)

LOSE_LINES: tuple[str, ...] = (
    "The word was {word}. RIP — rebased onto the main branch in the sky.",
    "Answer: {word}. Consider this a feature, not a bug.",
    "It was '{word}'. The gallows have excellent uptime.",
)


def mask(word: str, guessed: set[str]) -> str:
    return " ".join(c if c in guessed else "_" for c in word)


def play_round(word: str) -> bool:
    guessed: set[str] = set()
    wrong = 0

    while wrong < MAX_WRONG:
        print()
        print(gallows(wrong))
        print()
        print("Word: ", mask(word, guessed))
        print(f"Wrong: {wrong}/{MAX_WRONG}   Guessed: {''.join(sorted(guessed)) or '—'}")

        if all(c in guessed for c in word):
            print()
            print(random.choice(WIN_LINES))
            return True

        raw = input("Guess a letter: ").strip().lower()
        if len(raw) != 1 or not raw.isalpha():
            print("One letter A–Z, please.")
            continue

        letter = raw
        if letter in guessed:
            print("You already tried that letter.")
            continue

        guessed.add(letter)
        if letter not in word:
            wrong += 1

    print()
    print(gallows(wrong))
    print()
    print(random.choice(LOSE_LINES).format(word=word))
    return False


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gallows Humor — terminal hangman (stdlib only).",
    )
    parser.add_argument(
        "-c",
        "--category",
        choices=sorted(CATEGORIES.keys()),
        default="mix",
        help="Word pool: code (dev terms), words (general), mix (both).",
    )
    args = parser.parse_args()

    print("Gallows Humor — guess the word before the ASCII art runs out.")
    print("Categories:", ", ".join(f"{k}" for k in CATEGORIES))
    print(f"Using pool: {args.category}\n")

    while True:
        word = pick_word(args.category)
        play_round(word)
        again = input("\nPlay again? [y/N] ").strip().lower()
        if again not in ("y", "yes"):
            print("Bye!")
            break


def run() -> None:
    """CLI entry: same as main(), but exits cleanly on Ctrl+C."""
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted — exiting.")
        sys.exit(130)


if __name__ == "__main__":
    run()
