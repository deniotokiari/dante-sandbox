# Plan: 78

## Pipeline

`feature`: new user-facing screen (static web page) in an existing product; several outcomes (title, filter, checkboxes, empty state)

## Skipped

- none (stitch pass done; design PNG in `design/S-todos.png`)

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

## Must / deferred

- Must: AC-1 to AC-14
- Deferred: editing items from the page, syncing `todo.json` with the page, JS test tooling (a new dependency)

## Assumptions

- The page reads `web/todos.json` as the intake says; `todo.py` itself stores `todo.json` in the current directory, so the user copies it with `python3 todo.py export web/todos.json`. A sample `web/todos.json` is committed.
- Checkboxes are read-only; filter is a case-insensitive substring match; item text is shown literally (no HTML).
- Missing or invalid `todos.json` (or JSON that is not an array) shows "Could not load todos" (wording is our default; the intake is silent).
- The page is served over HTTP; `file://` is not supported (browsers block `fetch` of local files).
- No JS test tooling: behaviour ACs are checked manually, and Python `unittest` checks file structure and sample data.

## Open questions (defaults)

- none (the `todos.json` vs `todo.json` question is resolved by the default above)

## Tasks

Tasks are in `tasks.md`:

- [ ] T-1 Page skeleton: title, filter input, list render with read-only checkboxes, sample data | owner: dev | files: web/index.html, web/style.css, web/app.js, web/todos.json, tests/test_web.py | tests: tests/test_web.py | covers: AC-1, AC-2, AC-3, AC-4, AC-12, AC-13 | done when: tests/test_web.py passes (files exist, sample parses, no external URLs, no package manifest, no innerHTML) and manual: `python3 -m http.server` in web/ shows two rows, unchecked/checked, clicking does not toggle, `<b>x</b>` literal
- [ ] T-2 Filter by text (case-insensitive, trimmed, blank shows all) | owner: dev | files: web/app.js, tests/test_web.py | tests: tests/test_web.py | covers: AC-5, AC-6, AC-7 | done when: tests pass and manual: "milk" and "MILK" show only "buy milk"; clearing shows both
- [ ] T-3 Empty and error states in a `role="status"` paragraph | owner: dev | files: web/app.js, web/index.html, web/style.css, tests/test_web.py | tests: tests/test_web.py | covers: AC-8, AC-9, AC-10, AC-11 | done when: tests pass and manual: `[]` shows "Nothing to do"; missing file, `{oops` and `{"a":1}` show "Could not load todos"; filter "zzz" shows neither message
- [ ] T-4 README usage note (export to web/todos.json, serve over HTTP, file:// unsupported) | owner: dev | files: README.md | tests: none | covers: AC-13 | done when: README documents the three steps and the page copy
- [ ] T-5 Regression guard: `todo.py` untouched, suite and build pass | owner: dev | files: tests/test_web.py | tests: tests/test_web.py | covers: AC-14 | done when: `python3 -m unittest discover -s tests -t .` and `python3 -m compileall -q .` pass and `git diff main -- todo.py` is empty

## Redactions and hidden text

- none

## Author write access

yes

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md` · requirements: `requirements.md` · design: `design.md` · architecture: `architecture.md` · tasks: `tasks.md`
- design image: `design/S-todos.png`
