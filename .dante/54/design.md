# Design: 54

## Inventory

- Output conventions in `todo.py` (reuse all): success lines on stdout (`added N. text`, `exported N item(s) to <file>`); errors on stderr as `error: ...`; exit 0 ok, 2 usage/blank text, 1 export failure — `/home/runner/work/dante-sandbox/dante-sandbox/todo.py` (`add`, `render`, `export`, `main`)
- List line format `N. [ ] text` / `N. [x] text`, empty message `no items yet` — `todo.py` `render`
- Singular/plural rule `item`/`items` in the export message — `todo.py` `export`
- Usage line `usage: todo.py add <text> | list | export <file>` on stderr, exit 2 — `todo.py` `main`
- Docs that echo the output: `README.md`, `CHANGELOG.md`

No new components. Only strings and one extra token in the `list` line change.

## Screens

### S-add-high (serves AC-1, AC-3, AC-6, AC-7, AC-9)

Wireframe (stdout unless marked):

```
$ todo.py add --high Pay rent
added 1. Pay rent

$ todo.py add Buy milk
added 2. Buy milk

$ todo.py add --high
error: item text is empty          (stderr, exit 2)
```

The `added` line is identical for high and normal items. The priority is shown only in `list`, so `add` output stays stable (AC-1 requires `added 1. Pay rent`). `--high` is recognized only as the first argument after `add`; `add Pay --high` stores the text `Pay --high`, and the output is `added 1. Pay --high` (AC-9).

| state | what the user sees |
|---|---|
| success | `added N. <text>`, exit 0 |
| error: no text or blank text (`add --high`, `add --high   `) | `error: item text is empty` on stderr, exit 2, store unchanged |
| error: bare `add` | usage line (stderr, exit 2), as today |
| empty list | same success line, `added 1. <text>` |
| long text | printed whole, no truncation |

Components: reuses `add` and `main` output paths in `todo.py`. No new component.

### S-list (serves AC-2, AC-3, AC-4, AC-5, AC-6, AC-8)

Wireframe:

```
1. [ ] ! Pay rent
2. [ ] Buy milk
3. [x] ! File taxes
4. [x] Call mum
```

Layout: `N. [done] ` then `! ` for high items only, then the text. Non-high lines are unchanged byte for byte. The `!` sits after the done mark so the numbering and the `[ ]` column stay aligned across lines. An item whose text starts with `!` but is not high, such as `!wow`, prints as `3. [ ] !wow`. It differs from a high item because the high marker is `! ` followed by the text, with a space after the `!` and an extra token. See Open questions on this ambiguity.

| state | what the user sees |
|---|---|
| success | lines as above, exit 0 |
| empty | `no items yet`, exit 0 |
| legacy item (no `high` field) | `1. [ ] Old`, no `!` (AC-5) |
| high and done | `1. [x] ! Pay rent` (AC-8) |
| long / partial | one line per item, no wrapping or truncation by the program |

Components: reuses `render` in `todo.py`. The change is one conditional token, read with `it.get("high", False)`.

### S-usage (serves AC-7 and the Impact note "usage message should mention --high")

Wireframe (stderr, exit 2):

```
usage: todo.py add [--high] <text> | list | export <file>
```

Shown for no arguments, an unknown command, `list` with extra arguments, `export` without exactly one argument, and bare `add`.

| state | what the user sees |
|---|---|
| any unrecognized invocation | usage line on stderr, exit 2 |
| `add --high` with no text | not the usage line; `error: item text is empty` (AC-7) |

Components: reuses the usage string in `main` in `todo.py`. Only the text changes.

### S-export-json (serves AC-11 to AC-19; slice 2)

Wireframe:

```
$ todo.py export out.json
exported 2 items to out.json

$ todo.py export out.json        (1 item)
exported 1 item to out.json

$ todo.py export out.json        (empty list)
exported 0 items to out.json

$ todo.py export out.json        (file exists)
error: cannot export to out.json: file already exists      (stderr, exit 1)

$ todo.py export nodir/out.json
error: cannot export to nodir/out.json: No such file or directory   (stderr, exit 1)
```

File content (same indent=2 style as `save`):

```
[
  {
    "text": "Pay rent",
    "done": false,
    "high": true
  },
  {
    "text": "Buy milk",
    "done": true,
    "high": false
  }
]
```

An empty list writes `[]`. Key order is `text`, `done`, `high`. A legacy item gets `"high": false`. The file is written with `ensure_ascii` left at its default, so it is valid JSON and round-trips via `json.load` (AC-17). The file extension is not checked: `out.txt` also gets JSON (AC-18).

| state | what the user sees |
|---|---|
| success, N>=2 or 0 | `exported N items to <file>`, exit 0 |
| success, N=1 | `exported 1 item to <file>`, exit 0 |
| error: file exists | `error: cannot export to <file>: file already exists`, exit 1, file untouched |
| error: OS failure | `error: cannot export to <file>: <OS reason>`, exit 1, no file created |
| error: wrong argument count | usage line, exit 2 |
| long (1000 items) | same one-line summary, no per-item output |

Nothing is written to a partial file on failure: the file is opened with mode `x` and the JSON is built before opening (suggested to SA so an error never leaves an empty file behind).

Components: reuses `export` in `todo.py`, keeping its message and exit-code scheme. Only the file body changes.

## Copy

| key | text |
|---|---|
| add success | `added {N}. {text}` |
| add empty text | `error: item text is empty` |
| list high prefix | `! ` (exclamation mark plus one space) |
| list empty | `no items yet` |
| usage | `usage: todo.py add [--high] <text> | list | export <file>` |
| export success (1) | `exported 1 item to {file}` |
| export success (0 or 2+) | `exported {N} items to {file}` |
| export exists | `error: cannot export to {file}: file already exists` |
| export OS failure | `error: cannot export to {file}: {reason}` |

## Accessibility

- Errors go to stderr with a non-zero exit code (2 for usage and blank text, 1 for export failures). Success goes to stdout with exit 0.
- Priority is shown as the literal `!` character, not by color or style, so it works in pipes, logs and screen readers. A screen reader may read `!` as "exclamation"; the position (before the text) makes the meaning predictable. The README should explain it.
- `list` is one item per line with a fixed `N. [ ] ` prefix, so `grep '\] !'` and `cut` parse it. The JSON export is the machine-readable form.
- No ANSI color codes and no interactive prompts.
- Each error says what failed and why. The file-exists error implies the next step (pick a new name); no extra text is added, to keep the exact strings the ACs require.

## Open questions

- A normal item with text `! x` (typed by the user) prints identically to a high item `x`, so `list` cannot tell them apart. This is inherent in the `! ` prefix required by the intake; ignore it — default: accept, document in README (BA edge case already covers `!wow`).

## Checklist

N/A: GUI states such as loading, focus order and keyboard access (CLI only); responsive layout (not multi-device); static HTML mock (intake does not ask for one).
