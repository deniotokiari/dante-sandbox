# Project: dante-sandbox

## Stack

Python 3 (standard library only), single module `todo.py`; tests with `unittest`.

## Layout

- `todo.py`: the CLI (add, list, export).
- `tests/`: unittest suite (`test_todo.py`).
- `README.md`, `CHANGELOG.md`: user docs and Keep a Changelog file.
- `docs/`: extra docs. `.github/workflows/`: `ci.yml`, `dante.yml`.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | `python3 -m compileall -q .` | from-CI |
| build | N/A | guessed |
| run | `python3 todo.py <command>` | guessed |

## Conventions

Conventional Commits in history (`docs: ...`); CHANGELOG follows Keep a Changelog; CLAUDE.md only holds dante keys. `todo.json` and `__pycache__/` are git-ignored.

## CI and setup

GitHub Actions `ci.yml`: compileall and unittest. `dante.yml` runs dante.

## Glossary

none

## UI

N/A (command line only)

## Gaps

No linter beyond compileall.
