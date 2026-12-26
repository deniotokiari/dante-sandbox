# Requirements: 54

## Flows

### Main

Slice 1 (G-1, releasable alone):
1. User runs `todo.py add --high Pay rent`. The item is stored with priority high; output `added 1. Pay rent`.
2. User runs `todo.py list`. The item prints as `1. [ ] ! Pay rent`; non-high items print unchanged (`2. [ ] Buy milk`).

Slice 2 (G-2, depends on slice 1 being merged):
1. User runs `todo.py export out.json`. A JSON array of all items is written, each with `text`, `done`, `high`.
2. Output `exported N item(s) to out.json`, exit 0.

### Alternative

- `add` without `--high`: item stored as not high; `list` shows no `!`.
- Empty list: `list` prints `no items yet`; `export` writes `[]` and reports `exported 0 items to <file>`.
- Legacy `todo.json` items lacking the priority field: treated as not high in `list` and exported with `"high": false`.

### Error

- `add --high` with no text or blank text: `error: item text is empty` on stderr, exit 2, nothing stored.
- `export <file>` where the file exists: `error: cannot export to <file>: file already exists`, exit 1, file untouched.
- `export <file>` with OS failure (e.g. missing directory): `error: cannot export to <file>: <reason>`, exit 1.

## Edge cases

- Empty or missing input: `add --high` alone or `add --high   ` is rejected (exit 2). Missing `todo.json` behaves as empty list.
- `--high` only recognized as the first argument after `add` (as written in intake); `add Pay --high` stores the literal text `Pay --high` as a normal item.
- Text beginning with `!` (e.g. `add !wow`) is stored as a normal item and displays without extra marker; only the `high` flag produces the prefix.
- Limits: no limit on item count; export includes all items in list order.
- Invalid input: unknown option such as `add --urgent x` is not special-cased (stored as text, as today); not widened.
- Permissions: unwritable target for export gives the OS-failure error, exit 1.
- Concurrency: none beyond existing single-file read/write behavior (no locking added).
- First run vs existing data: old `todo.json` without `high` loads without error; saving after `add` keeps legacy items valid.
- Special characters in text (quotes, unicode, newlines-free) are valid JSON in export and round trip via `json.load`.
- Dependency failure: unreadable or corrupt `todo.json` is current behavior, unchanged.

## Acceptance criteria

Slice 1 (G-1):
- AC-1 (G-1): Given an empty list, when the user runs `add --high Pay rent`, then stdout is `added 1. Pay rent`, exit code 0, and `todo.json` holds one item `{"text": "Pay rent", "done": false, "high": true}`.
- AC-2 (G-1): Given the list holds a high item "Pay rent" at position 1, when the user runs `list`, then the output line is `1. [ ] ! Pay rent`.
- AC-3 (G-1): Given an empty list, when the user runs `add Buy milk`, then the item is stored with `"high": false` and `list` prints `1. [ ] Buy milk` with no `!`.
- AC-4 (G-1): Given a list with a high item "Pay rent" and normal item "Buy milk", when the user runs `list`, then the output is exactly `1. [ ] ! Pay rent` and `2. [ ] Buy milk` on separate lines, numbering unchanged.
- AC-5 (G-1): Given a `todo.json` containing `[{"text": "Old", "done": false}]` (no priority field), when the user runs `list`, then it prints `1. [ ] Old` with no `!` and exit 0.
- AC-6 (G-1): Given a legacy item as in AC-5, when the user runs `add --high New`, then the list shows `1. [ ] Old` and `2. [ ] ! New`.
- AC-7 (G-1): Given any list, when the user runs `add --high` or `add --high    ` (no usable text), then stderr is `error: item text is empty`, exit code 2, and `todo.json` is unchanged.
- AC-8 (G-1): Given a high item that is done, when the user runs `list`, then the line shows both marks as `1. [x] ! Pay rent`.
- AC-9 (G-1): Given the user runs `add Pay --high`, when the list is shown, then the item text is `Pay --high`, stored with `"high": false`, and printed `1. [ ] Pay --high`.
- AC-10 (G-1): Given slice 1 is released without slice 2, when the user runs `export out.txt` on a list of `[ ] Buy milk`, then the existing plain-text export behavior is unchanged (regression); the written line for a high item has no priority marker required.

Slice 2 (G-2):
- AC-11 (G-2): Given items "Pay rent" (high, not done) and "Buy milk" (normal, done), when the user runs `export out.json` and out.json does not exist, then the file parses as JSON equal to `[{"text": "Pay rent", "done": false, "high": true}, {"text": "Buy milk", "done": true, "high": false}]`, stdout is `exported 2 items to out.json`, exit 0.
- AC-12 (G-2): Given exactly one item, when the user runs `export out.json`, then stdout is `exported 1 item to out.json`.
- AC-13 (G-2): Given an empty or missing `todo.json`, when the user runs `export out.json`, then out.json contains the JSON `[]`, stdout is `exported 0 items to out.json`, exit 0.
- AC-14 (G-2): Given a legacy item without a priority field, when exported, then it appears with `"high": false`.
- AC-15 (G-2): Given `out.json` already exists with content "keep", when the user runs `export out.json`, then stderr is `error: cannot export to out.json: file already exists`, exit code 1, and the file content is still "keep".
- AC-16 (G-2): Given the target directory does not exist, when the user runs `export nodir/out.json`, then stderr starts with `error: cannot export to nodir/out.json:`, exit code 1, and no file is created.
- AC-17 (G-2): Given an item text containing quotes and unicode, e.g. `Say "hi" café`, when exported, then `json.load` of the file returns the identical text.
- AC-18 (G-2): Given slice 2 is released, when the user runs `export out.txt`, then the file contains JSON (no plain-text format option exists), per the Q-1 default.
- AC-19 (G-2): Given a list of 1000 items, when the user runs `export out.json`, then it completes in under 2 seconds and the file holds 1000 entries.

## Impact

- Slice 1: changes `add` argument parsing, item shape (new `high` field), and `list` rendering. Existing `todo.json` files and existing `add`/`list` behavior must keep working (AC-3, AC-5, AC-6, AC-9). Usage message should mention `--high`. Users: all CLI users; legacy data is the risk.
- Slice 2: behavior change of an existing command. `export` previously wrote plain-text `[x] text` lines; anyone parsing that output breaks (breaking change; note in CHANGELOG, README update). Never-overwrite and exit 1 behavior retained (AC-15, AC-16). Slice 1 must be merged first so `high` exists.
- Slice independence: slice 1 alone leaves plain-text export working (AC-10).

## Glossary

- high priority: boolean `high` field on an item, set via `add --high`; shown as `! ` prefix in `list`.
- JSON export: the file written by `export <file>`, a JSON array of `{text, done, high}`.

## Assumptions

- Field name is `high` (boolean); intake only requires a boolean flag.
- `list` format is `N. [ ] ! text` (prefix `! ` placed after the done mark, before the text); intake says keep numbering, layout left to BA.
- Export JSON is a top-level array in list order, indented as `save` does is acceptable (formatting not specified).
- Q-1 default applies: JSON replaces plain text outright, no format option.
- Item `high` is written only by `add --high`; no way to change it later (out of scope).
- Performance threshold in AC-19 is a modest sanity bound, not a measured requirement.

## Open questions

- Q-1 (to human): Should JSON export replace the existing plain-text export outright, with no format option? default: yes, replace.

## Checklist

N/A: permissions and roles (single-user local CLI); accessibility, privacy and security (local files only, no new data exposure).
