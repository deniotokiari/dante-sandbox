# todo

A tiny to-do list on the command line. Standard library only.

## Commands

- `python3 todo.py add <text>`: add an item (surrounding whitespace is trimmed). Blank text is rejected with `error: the item text is empty` and exit code 2.
- `python3 todo.py add --high <text>`: add a high-priority item. `--high` counts only as the first argument after `add`; anywhere else it is part of the text (`add Pay --high` adds the text `Pay --high`). `--high` with no text is rejected like blank text.
- `python3 todo.py list`: show all items, e.g. `1. [ ] buy milk`. High-priority items get a `! ` prefix after the done mark, e.g. `1. [ ] ! pay rent` or `2. [x] ! call mum`; items saved before priority existed show as normal. With no items it prints `No todos.`.
- `python3 todo.py export <file>`: write all items to `<file>` as a JSON array of `{"text", "done", "high"}` objects, e.g. `[{"text": "Pay rent", "done": false, "high": true}]`. Items saved before priority existed export with `"high": false`. With no items the file holds `[]`. It prints `exported N items to <file>` (`exported 1 item to <file>` for one). There is no plain-text format, whatever the file extension. It never overwrites: if `<file>` already exists, or cannot be written (e.g. the directory is missing), it prints `error: cannot export to <file>: ...` and exits with code 1, leaving any existing file untouched.
- `python3 todo.py clear`: remove all items. It prints `Cleared.` and exits with code 0, also when there were no items. Extra arguments are a usage error (exit code 2).
- `python3 todo.py count`: print the number of items. It prints only the number, `0` when there are none.
- `python3 todo.py last`: print the text of the newest (last added) item, with no index, done mark or `!` prefix. With no items it prints `No todos.` and exits with code 0. It does not change the list. Extra arguments are a usage error (exit code 2).

## Tests

`python3 -m unittest` from the repo root.
