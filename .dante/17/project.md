# Project: dante-sandbox

## Stack

Python 3 (standard library only), single module `todo.py`; tests with `unittest`.

## Layout

- `todo.py`: the to-do CLI (add, list, export).
- `tests/`: `test_todo.py` (unittest).
- `docs/`: documentation.
- `README.md`: command reference.
- `.github/workflows/`: `ci.yml`, `dante.yml`.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py list` | guessed |

## Conventions

CLAUDE.md only holds dante settings. Commits use `dante(<id>): <what>`. README documents each command.

## CI and setup

`.github/workflows/ci.yml` runs the checks; `dante.yml` is the dante caller.

## Glossary

none

## UI

N/A (CLI output only)

## Gaps

No lint or build tooling found.
