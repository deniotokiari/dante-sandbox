# Plan: 73

## Pipeline

`quick-fix`: small new CLI command with one test; 1-2 criteria, 1 task, no new dependency.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given a store with 3 items, when `todo.py count` runs, then it prints `3 items` and exits 0.
- AC-2 (G-1): Given a store with 1 item, when `todo.py count` runs, then it prints `1 item`; given an empty store, it prints `0 items`.

## Must / deferred

- Must: AC-1, AC-2
- Deferred: none

## Assumptions

- Exit code is 0; `count` takes no arguments (extra arguments fall to the usage error).

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Add `count` command and test | owner: dev | files: todo.py, tests/test_todo.py | tests: tests/test_todo.py | covers: AC-1, AC-2 | done when: unittest passes with the new count tests

## Redactions and hidden text

- none

## Author write access

unknown (no writer event; issue labeled dante by a writer)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
