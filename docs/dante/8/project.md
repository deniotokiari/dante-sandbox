# Project: dante-sandbox

## Stack

Python 3, standard library only. No package manager.

## Layout

- `todo.py`: the whole CLI (load/save to `todo.json` in the cwd, `add`, `list`, `main(argv)`).
- `tests/`: unittest tests (`test_todo.py`).
- `docs/dante/`: dante run artifacts.
- `.github/workflows/dante.yml`: dante caller workflow.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py add <text>` / `python3 todo.py list` | from-CI |

## Conventions

No CLAUDE.md. Type-hinted functions, `main(argv) -> int` returns exit codes, usage to stderr with code 2. Commits: Conventional Commits seen in history (`ci:`, `spike:`).

## CI and setup

Only the dante caller workflow; no test workflow found.

## Glossary

- item: `{"text": str, "done": bool}` stored in `todo.json`.

## UI

N/A (CLI output only).

## Gaps

No linter or CI test job. The `run` command is taken from README.
