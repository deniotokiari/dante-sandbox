# Plan: 41

## Pipeline

`quick-fix`: one message string and its test, no new dependency or shape change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given an empty list (no `todo.json`), when `python3 todo.py list` runs, then it prints `no items yet` and exits 0.
- AC-2 (G-1): Given a list with the item "buy milk", when `python3 todo.py list` runs, then it prints `1. [ ] buy milk` as before.

## Must / deferred

- Must: AC-1, AC-2
- Deferred: none

## Assumptions

- Only the empty-list message changes.

## Open questions (defaults)

- none

## Tasks

- [x] T-1 Change the empty-list message to `no items yet` | owner: dev | files: todo.py, tests/test_todo.py | tests: tests/test_todo.py | covers: AC-1, AC-2 | done when: `python3 -m unittest discover -s tests -t .` passes and `render([])` returns `no items yet`

## Redactions and hidden text

- none

## Author write access

yes

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
