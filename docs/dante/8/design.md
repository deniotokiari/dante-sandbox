# Design: 8

## Inventory

- Usage line, printed to stderr, exit 2 for any unrecognised input: `print("usage: todo.py add <text> | list", file=sys.stderr)` in `main` — `/home/runner/work/dante-sandbox/dante-sandbox/todo.py`. Reuse it, extended with `export <file>`.
- Success line on stdout, lowercase, no trailing period, echoes the input (`added 1. text`) — `add()` in `todo.py`. The export confirmation follows this style.
- `main(argv) -> int` returns the exit code, and output goes through `print` — `todo.py`. Reuse.
- `render()` output (`1. [x] text`) is the screen format for `list`. The export file deliberately drops the index (AC-2) and keeps the `[x]`/`[ ]` box — `todo.py`.
- No existing error-message convention (there are no error paths today). This design introduces `error: <what happened>` on stderr.

## Screens

### S-export-success (serves AC-1, AC-2, AC-3, AC-9)

Terminal, with items `buy milk` (not done) and `call mum` (done):

```
$ python3 todo.py export out.txt
exported 2 items to out.txt
$ echo $?
0
```

File `out.txt` (exact bytes; each line ends with `\n`, no index prefix):

```
[ ] buy milk
[x] call mum
```

| state | what the user sees |
|---|---|
| success | stdout: `exported 2 items to out.txt`; exit 0; file holds one line per item in stored order |
| empty (no `todo.json` or `[]`) | stdout: `exported 0 items to out.txt`; exit 0; file exists with zero bytes |
| single item | stdout: `exported 1 item to out.txt` (singular) |
| long / partial | Long text is written verbatim on one line, not truncated or wrapped. Text containing a newline spans lines (unspecified in requirements, not escaped). There is no partial state in the design: on a write error the CLI prints S-export-error and exits non-zero. |
| loading | N/A: instant local write |

Components: reuse `load()` and `main` branch in `todo.py`. The file line format `[x] text` / `[ ] text` reuses the box logic from `render()` without the index. No new component.

### S-export-refused (serves AC-4, AC-5, AC-7, AC-8)

Target exists (file, directory or symlink), or cannot be written. Nothing on stdout.

```
$ python3 todo.py export out.txt
error: cannot export to out.txt: file already exists
$ echo $?
1
```

```
$ python3 todo.py export outdir
error: cannot export to outdir: file already exists
```

```
$ python3 todo.py export missing/out.txt
error: cannot export to missing/out.txt: No such file or directory
```

```
$ python3 todo.py export /root/out.txt
error: cannot export to /root/out.txt: Permission denied
```

| state | what the user sees |
|---|---|
| exists (file, directory, symlink) | stderr: one `error:` line naming the path; exit 1; existing path untouched; stdout empty |
| missing parent dir | stderr: `error: cannot export to <path>: No such file or directory`; exit 1; no file created |
| no permission | stderr: `error: cannot export to <path>: Permission denied`; exit 1 |
| race (file created between check and write) | Same text as "exists". This is the exclusive-creation failure (AC-8), and the file keeps its content. |
| other OS error | stderr: `error: cannot export to <path>: <OS reason>`; exit 1; no traceback |

Components: new `error:` line format, because there is no existing error convention. It is one line and it names the path (AC-4). The reason after the colon is the OS message (`strerror`) for OS errors. The "exists" wording is fixed copy, so the same text appears however the existing path was detected.

### S-export-usage (serves AC-6, AC-10, AC-11)

```
$ python3 todo.py export
usage: todo.py add <text> | list | export <file>
$ echo $?
2
```

```
$ python3 todo.py export a.txt b.txt
usage: todo.py add <text> | list | export <file>
```

| state | what the user sees |
|---|---|
| no file argument | stderr: the usage line; stdout empty; exit 2 |
| extra arguments | stderr: the usage line; exit 2; no file created |
| unknown command | stderr: the same updated usage line; exit 2 (AC-10) |

Components: reuse the existing usage print in `main`, with the string extended. One shared usage line keeps it consistent (the user sees all commands).

## Copy

| key | text |
|---|---|
| usage (all usage errors) | `usage: todo.py add <text> \| list \| export <file>` (printed without the backslash) |
| export success, plural or zero | `exported {n} items to {path}` |
| export success, one item | `exported 1 item to {path}` |
| target exists | `error: cannot export to {path}: file already exists` |
| OS failure | `error: cannot export to {path}: {os reason}` (for example `No such file or directory`, `Permission denied`) |
| file line, done | `[x] {text}` |
| file line, not done | `[ ] {text}` |

`{path}` is the argument exactly as the user typed it.

## Accessibility

- Errors and usage go to stderr, and the exit code is non-zero (1 for refusals and write failures, 2 for usage), so scripts and screen readers can tell them apart from normal output.
- Meaning never relies on color. No color or symbols are used in messages, and the `error:` prefix says what kind of message it is.
- Messages are single plain-text lines with no ANSI codes, box drawing or progress animation. They parse well with pipes and screen readers.
- The export file is plain text. `[x]` and `[ ]` are readable as text and carry no index, so it is greppable.
- Each error says what happened and names the path. The next step (pick another name or remove the file) is left to the user, in keeping with the no-overwrite and no `--force` scope.

## Open questions

- Should success print a confirmation line on stdout? The requirements do not specify it (they only forbid stdout output for the usage error). Default: yes, `exported N items to <path>`, in keeping with `added ...`. If BA or the user wants silent success, drop that line. Nothing else changes.
- Should refusals exit 1 rather than any other non-zero code? Default: 1.

## Checklist

N/A: responsive (single terminal, not multi-device), GUI focus order and keyboard access, visual mock (the intake does not ask for one), loading state (local instant write).
