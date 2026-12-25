# Project: dante-sandbox (todo)

## Stack

Python 3 (standard library only), `unittest`. No package manager dependencies.

## Layout

- `todo.py`: the whole CLI (`add`, `list`, `export`); items in `todo.json` in the current directory.
- `tests/test_todo.py`: unit tests. `docs/`, `CHANGELOG.md`, `README.md`, `pyproject.toml` (version 0.1.1).
- `.github/workflows/`: `ci.yml`, `dante.yml`.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py add <text>` | guessed |

## Conventions

CLAUDE.md only holds the dante block. Commits use Conventional Commits style.

## CI and setup

`ci.yml` runs `python3 -m unittest discover -s tests -t .` on push and pull request.

## Glossary

none

## UI

CLI only: `todo.py add|list|export`.

## Gaps

No linter configured.
