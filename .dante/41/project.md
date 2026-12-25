# Project: dante-sandbox

## Stack

Python 3 (stdlib only), no package manager dependencies. `pyproject.toml` holds name and version only.

## Layout

- `todo.py`: the whole CLI (add, list, export).
- `tests/test_todo.py`: unittest tests.
- `docs/`, `CHANGELOG.md`, `README.md`: docs.
- `.github/workflows/`: `ci.yml`, `dante.yml`.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py list` | guessed |

## Conventions

Conventional Commits style; Keep a Changelog; CLAUDE.md only holds the dante block.

## CI and setup

GitHub Actions `ci.yml` runs the unittest command above on push and pull_request.

## Glossary

none

## UI

N/A (CLI text output only)

## Gaps

No linter configured.
