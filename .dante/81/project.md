# Project: dante-sandbox

## Stack

Python 3 (stdlib only; `requirements.txt` pins `requests==2.34.2`, unused by `todo.py`). No package manager beyond pip.

## Layout

- `todo.py`: the whole CLI (add, list, export); items stored in `todo.json` in the current directory.
- `tests/test_todo.py`: unittest suite.
- `README.md`, `CHANGELOG.md`, `docs/`: documentation. `.github/workflows/`: `ci.yml`, `dante.yml`.
- `.dante/`: dante run records (not project context).

## Commands

| what | command | tag |
|---|---|---|
| install | `pip install -r requirements.txt` | guessed |
| test | `python3 -m unittest discover -s tests -t .` | verified |
| lint | N/A (CI runs `python3 -m compileall -q .`) | from-CI |
| build | N/A | guessed |
| run | `python3 todo.py list` | guessed |

## Conventions

CLAUDE.md only holds dante settings (artifacts_dir `.dante`, stitch on). Commit style appears to be short imperative subjects; dante commits use `dante(<id>): <what>`.

## CI and setup

GitHub Actions `ci.yml`: compileall, then unittest discovery. `dante.yml` runs dante.

## Glossary

- todo / item: a dict `{text, done, high}`.

## UI

N/A (CLI output only).

## Gaps

No linter or formatter configured.
