# Project: dante-sandbox

## Stack

Python 3 (stdlib only); `requirements.txt` pins `requests`, unused by `todo.py`.

## Layout

- `todo.py`: the to-do CLI (add, list, export, clear); items stored in `todo.json`.
- `tests/test_todo.py`: unittest suite. `docs/`: documentation. `CHANGELOG.md`, `README.md`.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | `python3 -m compileall -q .` | from-CI |
| build | N/A | guessed |
| run | `python3 todo.py <command>` | guessed |

## Conventions

Conventional Commits in history (`feat:`, `list:`). CLAUDE.md: `.dante/` folders are run records.

## CI and setup

GitHub Actions `ci.yml` (compileall + unittest on push/PR); `dante.yml` runs dante.

## Glossary

todo: one item `{text, done, high}`.

## UI

CLI text output only.

## Gaps

None found.
