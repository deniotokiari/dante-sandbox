# Project: dante-sandbox

## Stack

Python 3 (standard library only for `todo.py`); `requirements.txt` pins `requests`. No lock file.

## Layout

- `todo.py`: the to-do list CLI (add, list, export).
- `tests/test_todo.py`: unittest suite.
- `docs/`, `README.md`, `CHANGELOG.md`, `pyproject.toml`.
- `.github/workflows/`: `ci.yml`, `dante.yml`.

## Commands

| what | command | tag |
|---|---|---|
| install | `pip install -r requirements.txt` | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | `python3 -m compileall -q .` | from-CI |
| run | `python3 todo.py <add\|list\|export>` | guessed |

## Conventions

Conventional Commits style subjects in history. Messages are plain lines; errors go to stderr with exit code 2 for usage errors.

## CI and setup

GitHub Actions `ci.yml` on push and pull request: compileall, then unittest discover.

## Glossary

none

## UI

N/A (CLI output only)

## Gaps

No lint command found.
