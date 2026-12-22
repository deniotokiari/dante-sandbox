No architectural change: follows the `main(argv) -> int` branch pattern in todo.py (stdlib only, no new dependency, no data-model change).

Implementation notes for dev:

- Add `export(path: str) -> int` (or inline in `main`) in `todo.py`; `main` branches on `argv[0] == "export"` with `len(argv) == 2`, otherwise falls through to the usage line (exit 2).
- Create the file with `open(path, "x")` (exclusive creation, AC-8). Catch `FileExistsError` and print `error: cannot export to {path}: file already exists` (covers files, directories and symlinks, including the race). Catch other `OSError` and print `error: cannot export to {path}: {e.strerror}`. Both return 1 and print nothing to stdout (AC-13). Print the success line only after the write succeeded.
- Load items before opening the file, so `todo.json` is only read (AC-9). Lines are `f"[{'x' if done else ' '}] {text}\n"`; no index; default text encoding as `load`/`save`.
- Success line: `exported {n} item(s) to {path}` with the singular for n == 1.
- Update the usage string to `usage: todo.py add <text> | list | export <file>`.
- Security: path is used as given, the user is the one running the CLI; no overwrite is ever done. Error handling: no tracebacks for OS errors. Observability, performance, migration: N/A (tiny local CLI, no format change).
- Docs impact: README.md is the only doc; see the docs task.
