# Project: dante-sandbox

## Stack

Python 3 (standard library only for `todo.py`); `requirements.txt` pins `requests`. No package manager lock.

## Layout

- `todo.py`: the CLI (load, save, render, main)
- `tests/test_todo.py`: unittest suite
- `README.md`: command docs; `CHANGELOG.md`; `docs/`: docs
- `.github/workflows/`: `ci.yml`, `dante.yml`

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | `python3 -m compileall -q .` | from-CI |
| run | `python3 todo.py list` | guessed |

## Conventions

CLAUDE.md: dante run folders under `.dante/` are not project context. Commits use Conventional Commits style (`chore:`, `dante(<id>):`).

## CI and setup

GitHub Actions `ci.yml` on push and pull request: compileall, then `python3 -m unittest discover -s tests -t .`.

## Glossary

none

## UI

N/A (CLI output only)

## Gaps

No lint config found.
