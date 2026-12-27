# Project: dante-sandbox

## Stack

Python 3 (standard library only), a single-file CLI `todo.py`; tests with `unittest`.

## Layout

- `todo.py`: the CLI (add, list, export); items stored in `todo.json` in the current directory.
- `tests/test_todo.py`: unit tests.
- `README.md`: command documentation. `CHANGELOG.md`: changelog.
- `.github/workflows/`: `ci.yml`, `dante.yml`.
- `.dante/`: dante run records (not project context).

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py <command>` | guessed |

## Conventions

Conventional Commits-style subjects; small functions, `main(argv)` dispatches commands; errors go to stderr with exit code 2 (usage) or 1 (runtime). New commands are documented in README.md.

## CI and setup

GitHub Actions: `ci.yml` (checks) and `dante.yml` (dante runs).

## Glossary

todo: an item `{"text", "done", "high"}`.

## UI

N/A (CLI output only).

## Gaps

No lint or build command found.
