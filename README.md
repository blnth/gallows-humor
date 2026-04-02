# Gallows Humor

A tiny **terminal hangman** game with ASCII gallows, programming-flavored win/lose lines, and three word pools. **No dependencies** beyond Python 3.10+.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)

## Run

From the repo root:

```bash
python -m gallows_humor
```

Or install in a virtual environment and use the console script:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e .
gallows --help
```

## Options

- `--category code` — programming terms only  
- `--category words` — general vocabulary  
- `--category mix` — both (default)

Example:

```bash
python -m gallows_humor -c code
```

## How to play

Guess one letter at a time. You have six wrong guesses before the drawing completes.

## License

MIT — see [LICENSE](LICENSE).
