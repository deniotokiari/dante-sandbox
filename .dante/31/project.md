# Project: dante-sandbox

## Stack

Python 3 (standard library only). No package manager; `pyproject.toml` holds metadata only (todo 0.1.1).

## Layout

- `todo.py`: the whole CLI (`add`, `list`, `export`); items stored in `todo.json` in the current directory.
- `tests/test_todo.py`: unittest suite.
- `docs/dante/`, `.dante/`: dante run records. `.github/`: CI and dante workflows.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py add <text>` / `list` / `export <file>` | from-CI |

## Conventions

CLAUDE.md: dante run records live under `.dante/`. Commits: Conventional Commits style. Errors print `error: ...` to stderr with a non-zero exit code (see `export`).

## CI and setup

GitHub Actions `ci.yml` runs `python3 -m unittest discover -s tests -t .`.

## Glossary

none

## UI

N/A (CLI only)

## Gaps

No linter configured.
