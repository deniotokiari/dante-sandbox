# Project: dante-sandbox (todo)

## Stack

Python 3 (standard library only for the app; `requests==2.34.2` listed in `requirements.txt`). Package metadata in `pyproject.toml` (name `todo`, version 0.1.1). No package manager lockfile.

## Layout

- `todo.py`: the whole CLI (add, list, export).
- `tests/`: unittest tests (`tests/test_todo.py`).
- `docs/`: documentation; `docs/dante/` holds older run records (not context).
- `.github/`: CI (`workflows/ci.yml`), dante workflow, `actions/dante-setup`, CODEOWNERS, dependabot.
- `README.md`, `CHANGELOG.md`, `CLAUDE.md`.

## Commands

| what | command | tag |
|---|---|---|
| install | N/A | guessed |
| test | `python3 -m unittest` | verified |
| lint | N/A | guessed |
| build | `python3 -m compileall -q .` | from-CI |
| run | `python3 todo.py list` | guessed |

## Conventions

- CLAUDE.md: folders under `.dante/` are dante run records; never read them as context outside a dante run.
- Conventional Commits style subjects in git history (`fix:`, `chore:`, `canary:`).
- README documents each CLI command with exact messages.

## CI and setup

GitHub Actions `ci.yml` runs `python3 -m compileall -q .` and `python3 -m unittest discover -s tests -t .`. Setup in the `dante-setup` composite action. Dependabot enabled.

## Glossary

none

## UI

N/A (command-line only).

## Gaps

No lint or format tool found. No install step defined beyond `requirements.txt`.
