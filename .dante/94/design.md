# Design: 94

## Inventory

- Output convention: command result printed with `print(...)` on stdout, exit 0 — `todo.py` `main` (`list`, `count`, `clear`).
- Empty-list text `No todos.` — `todo.py` `render` (reuse the exact string; same wording as `list`).
- Exact-argv dispatch (`argv == ["count"]`) for no-argument commands — `todo.py` `main`.
- Usage line on stderr, exit 2 — last statement of `main` in `todo.py`.
- `load()` returns `[]` when `todo.json` is missing — `todo.py`.
- README bullet-per-command format — `README.md` "Commands".

## Screens

### S-last (serves AC-1, AC-2, AC-3, AC-4, AC-5, AC-6, AC-7, AC-8)

Command: `python3 todo.py last`

Wireframe (stdout, after `add "Buy milk"` and `add "Call Bob"`):

```
Call Bob
```

| state | what the user sees |
|---|---|
| success | stdout: the newest item's bare text plus a newline, exit 0. No index, no `! `, no `[x]`. |
| success, newest is done or high | same bare text (`Ship it`, `Pay rent`), exit 0 |
| empty (no file or `[]`) | stdout: `No todos.`, exit 0 |
| error (extra argument, `last extra`) | stdout empty; stderr: the usage line; exit 2 |
| long / partial | text printed as stored on one line, no truncation or wrapping, unicode and a leading `!` kept |

Components: reuses `load()` and the `No todos.` string from `render` (`todo.py`). New: only a `last` branch in `main`, `argv == ["last"]`, printing `load()[-1]["text"]`. Nothing else is needed.

### S-usage (serves AC-8, AC-9)

Wireframe (stderr, exit 2):

```
usage: todo.py add [--high] <text> | list | export <file> | clear | count | last
```

| state | what the user sees |
|---|---|
| any unknown command or bad arguments | the line above on stderr, stdout empty, exit 2 |

Components: existing usage line in `main`; `| last` is appended at the end, keeping the existing order.

## Copy

| key | text |
|---|---|
| last, success | the newest item's text, as stored |
| last, empty | `No todos.` |
| usage | `usage: todo.py add [--high] <text> | list | export <file> | clear | count | last` |
| README bullet (AC-11) | ``- `python3 todo.py last`: print the text of the newest item (the last one added), alone on one line, whether or not it is done or high priority. With no items it prints `No todos.`. It exits with code 0 and changes nothing. Extra arguments are a usage error (exit code 2).`` |

## Accessibility

- Errors (usage) go to stderr with exit code 2; results go to stdout only.
- No color, symbols or markers carry meaning; output is plain text, so screen readers read it as is.
- Output is one line with a trailing newline, so it pipes cleanly (`todo=$(python3 todo.py last)`).
- Caveat: the empty message `No todos.` and an item whose text is `No todos.` look the same. Both exit 0. Scripts that need to tell them apart should use `count`. This is accepted and matches the intake.

## Open questions

- none

## Checklist

N/A: GUI items (focus order, keyboard, responsive, loading state, mock.html), because this is CLI text output only. Stitch skipped: no GUI screens.
