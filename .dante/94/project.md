# Project: dante-sandbox (todo)

## Stack

Python 3 (standard library only for `todo.py`); `requests==2.34.2` listed in requirements.txt (unused by `todo.py`). `pyproject.toml` declares project `todo` 0.1.1. No package manager step.

## Layout

- `todo.py`: the whole CLI (`load`, `save`, `add`, `render`, `export`, `main`); items stored in `todo.json` in the current directory as `{"text","done","high"}`.
- `tests/test_todo.py`: unittest suite.
- `README.md`: command reference (one bullet per command) and test instructions.
- `CHANGELOG.md`, `docs/dante`: changelog and dante docs.
- `.github/workflows/`: `ci.yml`, `dante.yml`.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | `python3 -m compileall -q .` | from-CI |
| run | `python3 todo.py <command>` | guessed |

## Conventions

- CLAUDE.md: `.dante/` folders are dante run records; read only your own run's.
- Commit style: Conventional Commits-like (`feat: add count command (#90)`).
- Commands are dispatched in `main(argv)` with exact argv matches; usage line lists all commands; errors go to stderr with exit code 2 for usage errors. README documents each command.

## CI and setup

`ci.yml` (push, pull_request): compileall, then `python3 -m unittest discover -s tests -t .`. `dante.yml` runs dante.

## Glossary

- item / todo: a dict `{text, done, high}`; `high` = high priority.

## UI

N/A (CLI output only; see README for output formats).

## Gaps

No lint or format tooling. `requests` is not used.
