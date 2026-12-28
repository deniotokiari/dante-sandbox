# Project: dante-sandbox

## Stack

Python 3 (stdlib only for the app; `requirements.txt` pins `requests`). No framework. Package metadata in `pyproject.toml` (project `todo`).

## Layout

- `todo.py`: the whole CLI (add, list, and other commands).
- `tests/test_todo.py`: unittest suite.
- `README.md`, `CHANGELOG.md`, `docs/`: documentation.
- `.github/workflows/`: `ci.yml`, `dante.yml`.

## Commands

| what | command | tag |
|---|---|---|
| install | `pip install -r requirements.txt` | guessed |
| test | `python3 -m unittest discover -s tests` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py <command>` | guessed |

## Conventions

CLAUDE.md: `.dante/` folders are dante run records. Commits for runs: `dante(<id>): <what>`.

## CI and setup

GitHub Actions: `ci.yml` (tests), `dante.yml` (dante runs).

## Glossary

none

## UI

N/A (CLI)

## Gaps

No lint or build command found.
