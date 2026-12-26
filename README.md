# todo

A tiny to-do list on the command line. Standard library only.

## Commands

- `python3 todo.py add <text>`: add an item (surrounding whitespace is trimmed). Blank text is rejected with `error: item text is empty` and exit code 2.
- `python3 todo.py add --high <text>`: add a high-priority item. `--high` counts only as the first argument after `add`; anywhere else it is part of the text (`add Pay --high` adds the text `Pay --high`). `--high` with no text is rejected like blank text.
- `python3 todo.py list`: show all items, e.g. `1. [ ] buy milk`. High-priority items get a `! ` prefix after the done mark, e.g. `1. [ ] ! pay rent` or `2. [x] ! call mum`; items saved before priority existed show as normal. With no items it prints `no items yet`.
- `python3 todo.py export <file>`: write all items to `<file>`, one per line as `[ ] buy milk` or `[x] call mum` (no index). Export is plain text and does not show the `!` priority marker yet. It never overwrites: it fails if `<file>` already exists.

## Tests

`python3 -m unittest` from the repo root.
