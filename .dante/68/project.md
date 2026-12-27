# Project: dante-sandbox (todo)

## Stack

Python 3 (CI uses the runner's `python3`; local 3.14.4). Standard library only (`unittest` for tests). `requirements.txt` pins `requests==2.34.2` but `todo.py` does not import it.

## Layout

- `todo.py`: the whole CLI (`add`, `list`, `export`); items stored in `todo.json` in the current directory.
- `tests/test_todo.py`: unittest suite (`tests/__init__.py` present).
- `README.md`: command documentation. `CHANGELOG.md`, `pyproject.toml` (version 0.1.1).
- `docs/dante/`, `.github/workflows/` (`ci.yml`, `dante.yml`).

## Commands

| what | command | tag |
|---|---|---|
| install | N/A (standard library only) | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | `python3 -m compileall -q .` | from-CI |
| build | N/A | guessed |
| run | `python3 todo.py <add\|list\|export> ...` | from-CI |

## Conventions

- CLAUDE.md: dante run folders under `.dante/` are never read as context outside a dante run. `artifacts_dir: .dante`.
- Conventional Commits style subjects in history (`chore:`, `dante(<id>):`).

## CI and setup

GitHub Actions `ci.yml` on push and pull request: checkout, `python3 -m compileall -q .`, `python3 -m unittest discover -s tests -t .`. No dante-setup composite found. `dante.yml` runs dante.

## Glossary

none

## UI

CLI only: usage line and messages on stderr, output on stdout.

## Gaps

- Usage line is hard-coded in `todo.py` (`main`); README does not quote it.
- Test run verified with `python3 -m unittest discover -s tests`; CI adds `-t .`.
