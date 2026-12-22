# Plan: 10

## Pipeline

`quick-fix`: one-line formatting check; the code appears to already satisfy it, at most a small test is added.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given a todo list with items "buy milk" and "walk dog", when `python3 todo.py list` runs, then the output is `1. [ ] buy milk` and `2. [ ] walk dog` on separate lines.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- `todo.py` `render` already numbers from 1 with a dot; if a test shows otherwise, fix only that difference.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Verify numbering and add a two-item regression test | owner: dev | files: tests/test_todo.py, todo.py (only if it differs) | tests: tests/test_todo.py | covers: AC-1 | done when: `python3 -m unittest` passes with a test asserting `1. [ ] buy milk\n2. [ ] walk dog`

## Redactions and hidden text

- none

## Author write access

yes

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
