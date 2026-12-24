# Plan: 25

## Pipeline

`quick-fix`: one small behavior fix in one function, no new dependency or data shape change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given an empty store, when `python3 todo.py add ""` or `python3 todo.py add "   "` runs, then stderr is `error: text is empty`, the exit code is 1, and `list` still prints `no items`.
- AC-2 (G-1): Given text `buy milk`, when `python3 todo.py add buy milk` runs, then it still prints `added 1. buy milk` and exits 0.

## Must / deferred

- Must: AC-1, AC-2
- Deferred: none

## Assumptions

- Whitespace-only text means empty after `strip()`; the joined arguments are checked.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Reject empty or whitespace-only text in `add` | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1, AC-2 | done when: `python3 -m unittest discover -s tests -t .` passes with new tests for AC-1 and AC-2

## Redactions and hidden text

- none

## Author write access

yes

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
