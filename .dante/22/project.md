# Project: dante-sandbox (todo)

## Stack

Python 3, standard library only. No package manager, no dependencies.

## Layout

- `todo.py`: the whole CLI (add, list, export); `render()` formats the list.
- `tests/test_todo.py`: unittest tests.
- `README.md`: command docs.
- `.github/`: CI and dante workflows (do not edit).
- `.dante/`: dante run records.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py list` | guessed |

## Conventions

CLAUDE.md only holds the dante block. Commits in history use `dante(<id>): <what>`. Plain functions, type hints, f-strings.

## CI and setup

`.github/workflows/ci.yml` runs `python3 -m unittest discover -s tests -t .` on push and PR. No setup steps.

## Glossary

none

## UI

CLI text output only (`render()` in `todo.py`).

## Gaps

No linter configured.
