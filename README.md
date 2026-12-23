# todo

A tiny to-do list on the command line. Standard library only.

## Commands

- `python3 todo.py add <text>`: add an item. Empty or whitespace-only text is rejected with `error: item text is empty` (exit 1) and the list is unchanged.
- `python3 todo.py list`: show all items, e.g. `1. [ ] buy milk`.
- `python3 todo.py export <file>`: write all items to `<file>`, one per line as `[ ] buy milk` or `[x] call mum` (no index). It never overwrites: it fails if `<file>` already exists.

## Tests

`python3 -m unittest` from the repo root.
