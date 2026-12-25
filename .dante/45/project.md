# Project: dante-sandbox

## Stack

Python 3 (stdlib only), single module `todo.py`; `pyproject.toml` (project `todo` 0.1.1), `requirements.txt`. No lockfile.

## Layout

- `todo.py`: the todo list module
- `tests/`: unittest suite (`test_todo.py`)
- `docs/`, `README.md`, `CHANGELOG.md`: documentation
- `.github/workflows/`: `ci.yml` (tests), `dante.yml` (dante runs)
- `.dante/`: dante run records (not project context)

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | N/A | guessed |

## Conventions

Conventional Commits in the history (`chore:`, `dante(<id>):`). CLAUDE.md holds only the dante block.

## CI and setup

GitHub Actions. `ci.yml` (on push and pull_request) has one job `test`: checkout (pinned by SHA, `persist-credentials: false`), then `python3 -m unittest discover -s tests -t .`. `permissions: contents: read`. A `dante-setup` composite exists under `.github/actions/dante-setup/`.

## Glossary

none

## UI

N/A

## Gaps

No lint or build command found.
