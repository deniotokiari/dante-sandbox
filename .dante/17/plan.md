# Plan: 17

## Pipeline

`quick-fix`: small output change to one command, one function, no new dependency or data shape change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given a list with 2 items `buy milk` and `call mum`, when `python3 todo.py list` runs, then it prints `1. [ ] buy milk`, `2. [ ] call mum`, then `2 items`.
- AC-2 (G-1): Given a list with 1 item `buy milk`, when `python3 todo.py list` runs, then it prints `1. [ ] buy milk` then `1 item`.
- AC-3 (G-1): Given an empty list, when `python3 todo.py list` runs, then it prints only `no items`.

## Must / deferred

- Must: AC-1, AC-2, AC-3
- Deferred: none

## Assumptions

- The count line follows the items directly, with no blank line between.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Add count line to list output | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1, AC-2, AC-3 | done when: `python3 -m unittest` passes with tests for AC-1..3

## Redactions and hidden text

- none

## Author write access

yes (admin)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
