# Project: dante-sandbox

## Stack

Python 3 (stdlib todo CLI, `todo.py`). `requirements.txt` pins `requests==2.31.0`; `pyproject.toml` has no dependencies. No lockfile.

## Layout

- `todo.py`: the CLI; `tests/`: unittest suite; `docs/`: docs; `.github/`: CI and dante workflows; `.dante/`: dante run records.

## Commands

| what | command | tag |
|---|---|---|
| install | `pip install -r requirements.txt` | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py list` | guessed |

## Conventions

Conventional Commits (from git history). CLAUDE.md only holds the dante block.

## CI and setup

GitHub Actions: `.github/workflows/ci.yml` runs the unittest command on push and pull request; `.github/actions/dante-setup` is the dante setup composite.

## Glossary

none

## UI

N/A

## Gaps

No lockfile; `requests` is not imported by `todo.py`, so tests do not exercise it.
