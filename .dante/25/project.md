# Project: dante-sandbox

## Stack

Python 3 (standard library only), `unittest`. No package manager.

## Layout

- `todo.py`: the whole CLI (add, list, export).
- `tests/test_todo.py`: unit tests.
- `README.md`, `docs/`: documentation.
- `.github/workflows/`: `ci.yml`, `dante.yml`.
- `.dante/`: dante run records (not project context).

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py <add\|list\|export>` | from-CI |

## Conventions

CLAUDE.md only holds the dante block. Errors go to stderr as `error: <message>` with exit 1; usage errors exit 2. Commit subjects `dante(<id>): <what>`.

## CI and setup

`ci.yml` runs `python3 -m unittest discover -s tests -t .` on push and pull_request. No setup steps.

## Glossary

none

## UI

N/A (CLI only)

## Gaps

No linter configured.
