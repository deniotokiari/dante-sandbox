# todo

A tiny to-do list on the command line. Standard library only.

## Commands

- `python3 todo.py add <text>`: add an item (surrounding whitespace is trimmed). Blank text is rejected with `error: item text is empty` and exit code 2.
- `python3 todo.py list`: show all items, e.g. `1. [ ] buy milk`. With no items it prints `no items yet`.
- `python3 todo.py export <file>`: write all items to `<file>`, one per line as `[ ] buy milk` or `[x] call mum` (no index). It never overwrites: it fails if `<file>` already exists.

## Tests

`python3 -m unittest` from the repo root.
