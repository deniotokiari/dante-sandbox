# Requirements: 78

## Flows

### Main

1. The owner runs `python3 todo.py export web/todos.json` and serves `web/` statically.
2. The owner opens `web/index.html` in a browser.
3. The page fetches `todos.json` from the same folder and shows the title "My todos", a filter text box, and one row per item with a read-only checkbox (checked iff `done` is true) and the item text.
4. The owner types in the filter box; rows whose text does not contain the typed text (case-insensitive) are hidden.
5. The owner clears the box; all rows show again.

### Alternative

- `todos.json` is `[]`: the page shows "Nothing to do" instead of rows.
- Filter matches no item while the list is non-empty: no rows shown (the empty-list message is not shown).

### Error

- `todos.json` missing (fetch fails or non-2xx) or not a valid JSON array: the page shows the message "Could not load todos" in place of the list; title and no rows remain; no uncaught script error blocks rendering.

## Edge cases

- Empty list: "Nothing to do" shown; filter box still present.
- Filter with no matches: zero rows, no "Nothing to do".
- Filter with different case or surrounding whitespace-only input: matching is case-insensitive; empty or whitespace-only input shows all items.
- Item text containing HTML characters (e.g. `<b>x</b>`): shown literally, not interpreted as markup.
- Old items without `high`: render normally (`high` is ignored).
- Item missing `done`: treated as not done.
- Long text: wraps, page remains usable.
- Opened via `file://`: fetch is blocked by the browser; this falls under the load error flow (documented in README, not solved).
- First run (no `web/todos.json` yet): load error message.
- Concurrency/permissions: N/A (static, read-only, single user).

## Acceptance criteria

- AC-1 (G-1): Given `web/todos.json` contains `[{"text":"buy milk","done":false},{"text":"call mom","done":true,"high":true}]`, when the page is opened over HTTP, then the title "My todos" is shown and exactly two rows appear, "buy milk" with an unchecked checkbox and "call mom" with a checked checkbox.
- AC-2 (G-1): Given the same data, when the page is shown, then the checkboxes are read-only: clicking one does not change its state.
- AC-3 (G-1): Given an item with text `<b>x</b>`, when the page is shown, then the row displays the literal text `<b>x</b>` and no bold element is created.
- AC-4 (G-1): Given an item without a `done` field, when the page is shown, then its checkbox is unchecked.
- AC-5 (G-2): Given items "buy milk" and "call mom", when the user types "milk" in the filter box, then only "buy milk" is visible.
- AC-6 (G-2): Given items "buy milk" and "call mom", when the user types "MILK", then "buy milk" is visible and "call mom" is hidden.
- AC-7 (G-2): Given a filter "milk" is applied, when the user clears the box, then both rows are visible again.
- AC-8 (G-2): Given a non-empty list, when the user types "zzz" matching nothing, then no rows are shown and "Nothing to do" is not shown.
- AC-9 (G-3): Given `web/todos.json` contains `[]`, when the page is opened, then "Nothing to do" is shown and no rows exist.
- AC-10 (G-3): Given `web/todos.json` is missing or contains invalid JSON such as `{oops`, when the page is opened, then "Could not load todos" is shown, no rows are shown, and "Nothing to do" is not shown.
- AC-11 (G-3): Given `web/todos.json` contains valid JSON that is not an array, such as `{"a":1}`, when the page is opened, then "Could not load todos" is shown.
- AC-12 (G-4): Given the repository, when `web/` is inspected, then it contains only plain `.html`, `.css`, `.js` files (and sample `todos.json`), with no package manifest, no build step, and no external script or stylesheet URLs.
- AC-13 (G-4): Given a fresh checkout with no install, when `web/` is served by any static server (e.g. `python3 -m http.server`), then the page works with no further command.
- AC-14 (G-1): Given the change, when `python3 -m unittest discover -s tests -t .` and `python3 -m compileall -q .` run, then both still pass and `todo.py` is unchanged (regression: CLI and `todo.json` storage unaffected).

## Impact

Additive only: new `web/` folder. `todo.py`, `todo.json` storage, tests and CI are untouched (covered by AC-14). Users: the list owner. Data: `web/todos.json` is a point-in-time copy from `export`; it can be stale versus `todo.json` (out of scope: sync). README may gain a short usage note.

## Glossary

- todos.json: the exported JSON array at `web/todos.json` that the page reads; distinct from `todo.json`, the CLI store.
- empty state: the "Nothing to do" message shown when the loaded list has zero items.

## Assumptions

- Follow the intake: the page reads `web/todos.json` (PO default).
- Missing or invalid `todos.json` (including non-array JSON) shows "Could not load todos"; this wording is a BA default, not in the intake.
- Filtering is a case-insensitive substring match on text; blank input shows all.
- Page is served over HTTP; `file://` is not supported.
- The sample `web/todos.json` is committed for demonstration.
- Checkboxes are display-only.
- NFR: no measurable performance threshold needed (tens of items, client-side filtering); no external network requests (AC-12). Accessibility: the filter box has an accessible label and each checkbox is associated with its item text (not separately verified by an AC).

## Open questions

none

## Checklist

N/A: permissions and roles, concurrency (static read-only page); performance threshold (trivial data size).
