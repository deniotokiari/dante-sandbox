# Project: dante-sandbox (todo)

## Stack

Python 3 (standard library only for `todo.py`), unittest. `pyproject.toml` declares package `todo` 0.1.1; `requirements.txt` lists `requests==2.34.2` (unused by `todo.py`). No lockfile.

## Layout

- `todo.py`: the whole CLI (`load`, `save`, `add`, `render`, `export`, `main`); items live in `todo.json` in the current directory as `[{"text", "done"}]`.
- `tests/test_todo.py`: unittest tests.
- `README.md`: command reference; `CHANGELOG.md`: release notes.
- `docs/dante/`, `.dante/`: dante artifacts (not project source).
- `.github/workflows/`: `ci.yml`, `dante.yml`; `.github/actions/dante-setup`.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A (standard library only) | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | `python3 -m compileall -q .` | from-CI |
| run | `python3 todo.py add <text> \| list \| export <file>` | guessed |

## Conventions

CLAUDE.md only holds the dante block (artifacts_dir `.dante`). Commits look like Conventional Commits (`chore:`, `feat:`). Error messages go to stderr as `error: ...`; exit 2 for usage/blank text, 1 for export failures.

## CI and setup

GitHub Actions `ci.yml` on push and pull_request: compileall, then unittest discover. `dante.yml` runs dante. A `dante-setup` composite action exists.

## Glossary

- item: a `{text, done}` dict in `todo.json`.

## UI

N/A (CLI output only: `list` prints `N. [ ] text` or `no items yet`).

## Gaps

- `export <file>` already exists and writes plain text lines, never overwrites; the intake asks for JSON export (a behavior change).
- No linter configured. `requests` in `requirements.txt` is unused.
