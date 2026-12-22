# Project: dante-sandbox

## Stack
Python 3, standard library only. Single module `todo.py`; tests in `tests/test_todo.py` (unittest).

## Commands
- install: none (stdlib only) · guessed
- test: `python3 -m unittest` from repo root · verified (2 tests pass)
- lint: none found · guessed
- build: none · guessed
- run: `python3 todo.py add <text>` / `python3 todo.py list` · from README

## Layout
- `todo.py`: CLI (`add`, `render`, `main`); store is `todo.json` in the cwd.
- `tests/`: unittest suite.
- `docs/dante/`: dante run artifacts.

## Conventions
No CLAUDE.md dante block found on the default branch; defaults apply.

## Gaps
No linter or CI configured for tests.
