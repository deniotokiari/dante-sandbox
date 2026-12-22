# Project: dante-sandbox

## Stack

Python 3 (standard library only), `unittest`. No package manager.

## Layout

- `todo.py`: the whole CLI (`add`, `list`, `export`); `main(argv)` returns the exit code.
- `tests/test_todo.py`: unit tests (`unittest`, run in a temp cwd).
- `README.md`: command docs. `.github/workflows/`: `ci.yml` (tests), `dante.yml`.
- `docs/dante/`: dante run artifacts.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py <add\|list\|export>` | guessed |

## Conventions

Errors go to stderr as `error: <message>` with exit code 1; usage errors exit 2. Commits use Conventional Commits.

## CI and setup

GitHub Actions `ci.yml`: `python3 -m unittest discover -s tests -t .` on push and PR.

## Glossary

none

## UI

N/A (CLI)

## Gaps

No linter configured. No CLAUDE.md.
