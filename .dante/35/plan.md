# Plan: 35

## Pipeline

`quick-fix`: one-line behavior fix in `add`, no new dependency or data shape change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given an empty list, when `python3 todo.py add "  buy milk  "` runs, then it prints `added 1. buy milk` and `todo.json` holds the text `buy milk`.
- AC-2 (G-1): Given text with no surrounding spaces, when `add "x y"` runs, then it stores `x y` unchanged (inner spaces kept) and blank text is still rejected with exit 2.

## Must / deferred

- Must: AC-1, AC-2
- Deferred: none

## Assumptions

- Blank-text rejection stays as is.
- The existing test `test_add_non_blank_text_unchanged` (expects `"  hi  "`) is updated to the new behavior.

## Open questions (defaults)

- none

## Tasks

- [x] T-1 Trim text in add | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1, AC-2 | done when: `python3 -m unittest discover -s tests -t .` passes and `add "  buy milk  "` prints `added 1. buy milk`

## Redactions and hidden text

- none

## Author write access

yes (deniotokiari, issue author; events file lists no writer events)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
