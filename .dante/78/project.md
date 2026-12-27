# Project: dante-sandbox (todo)

## Stack

Python 3 (standard library only), single module `todo.py`. `requirements.txt` pins `requests==2.34.2` (not used by `todo.py`). No frontend, no package manager lockfile.

## Layout

- `todo.py`: the CLI (add, list, export); items kept in `todo.json` in the current directory as `{"text", "done", "high"}`.
- `tests/`: `unittest` tests (`test_todo.py`).
- `docs/`: holds the `dante` folder (run records; not project docs).
- `README.md`, `CHANGELOG.md`, `pyproject.toml` (name `todo`, version 0.1.1).
- `.github/workflows/`: `ci.yml`, `dante.yml`.
- No `web/` folder exists yet.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A (no third-party imports) | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | `python3 -m compileall -q .` | from-CI |
| run | `python3 todo.py list` | guessed |

## Conventions

- CLAUDE.md only holds dante rules (run records under `.dante/` are never read outside a run).
- Commit subjects use Conventional Commits (`fix:`, `chore:`, `canary:`).
- README documents each CLI command with exact output strings; user-facing messages are lowercase (`nothing to do`).
- Type hints on functions, double quotes, 4-space indent.

## CI and setup

GitHub Actions `ci.yml` on push and pull request: checkout, `python3 -m compileall -q .`, `python3 -m unittest discover -s tests -t .`. No setup steps or caches. `dante.yml` runs dante.

## Glossary

- item: a todo entry `{"text", "done", "high"}`; `high` is optional in old data.
- export: writes items as a JSON array to a new file.

## UI

N/A for existing code (CLI output only). No HTML, CSS or JS, no design tokens.

## Gaps

- Storage file is `todo.json`; the issue says `todos.json` for the web page.
- No JS test tooling or lint exists.
