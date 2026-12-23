# Plan: 14

## Pipeline

`quick-fix`: one small bug fix in a single function, 1 acceptance criterion, no new dependency or data shape change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given a list holding one item `buy milk`, when `python3 todo.py add "   "` (or `add ""`) runs, then stderr is `error: item text is empty`, the exit code is 1, and the list still holds only `buy milk`.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- Text is joined from all arguments (as today) and checked after joining; "empty" means `text.strip() == ""`.
- With no text argument at all, the existing usage message stays as is.

## Open questions (defaults)

- none

## Tasks

- [x] T-1 Reject empty or whitespace-only text in `add` | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1 | done when: `python3 -m unittest` passes with new tests for `add ""` and `add "   "` (stderr, exit 1, list unchanged)

## Redactions and hidden text

- none

## Author write access

yes

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
