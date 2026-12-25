# Project: dante-sandbox (todo)

## Stack

Python 3 (no version pinned), standard library only for the app; `requests==2.31.0` listed in requirements.txt. No lockfile. Package metadata in pyproject.toml (`todo` 0.1.1).

## Layout

- `todo.py`: the command-line to-do app
- `tests/`: unittest tests
- `.github/`: workflows (ci, dante), dependabot.yml, `actions/dante-setup`
- `docs/dante/`: older dante run records (not read)
- `CHANGELOG.md`, `README.md`

## Commands

| what | command | tag |
|---|---|---|
| install | N/A (requirements.txt only lists `requests==2.31.0`) | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A | guessed |
| build | N/A | guessed |
| run | `python3 todo.py list` | guessed |

## Conventions

CLAUDE.md defines only the dante block (`artifacts_dir: .dante`). Commit messages appear to use Conventional Commits.

## CI and setup

GitHub Actions. `ci.yml` runs on push and pull request: checkout (pinned by SHA) then the unittest command. `dante.yml` runs dante. Composite action `dante-setup` exists. Dependabot is configured in `.github/dependabot.yml`.

## Glossary

none

## UI

N/A (command line only)

## Gaps

No lockfile, no lint, no pinned Python version.
