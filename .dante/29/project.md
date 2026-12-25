# Project: dante-sandbox

## Stack

Python 3 (standard library only). No package manager; `pyproject.toml` holds name and version only.

## Layout

- `todo.py`: the CLI (add, list, export).
- `tests/`: unittest tests.
- `CHANGELOG.md`: Keep a Changelog format; `pyproject.toml` holds the version (`0.1.0`).
- `.github/workflows/`: `ci.yml`, `dante.yml`.
- `docs/dante`, `.dante/`: dante records.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py list` | guessed |

## Conventions

CLAUDE.md: `.dante/` run records are never read as context outside a dante run. Commits use Conventional Commits (`chore: version 0.1.0 and CHANGELOG`). Changelog follows Keep a Changelog and SemVer.

## CI and setup

`ci.yml` runs `python3 -m unittest discover -s tests -t .` on push and pull request. `dante.yml` runs dante.

## Glossary

none

## UI

N/A

## Gaps

No lint or build tooling found.
