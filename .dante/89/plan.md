# Plan: 89

## Pipeline

`quick-fix`: small new CLI subcommand, one acceptance criterion, one task, no new dependency

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given two stored todos, when `python3 todo.py count` runs, then it prints `2` and exits 0; with no todos it prints `0`.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- With no todos it prints `0`.
- It prints only the number, with no extra text.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Add `count` command | owner: dev | files: todo.py, tests/test_todo.py | tests: tests/test_todo.py | covers: AC-1 | done when: `python3 -m unittest discover -s tests -t .` passes and `python3 todo.py count` prints the number of todos

## Redactions and hidden text

- none

## Author write access

yes

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
