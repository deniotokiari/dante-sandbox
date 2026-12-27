# Plan: 85

## Pipeline

`quick-fix`: one small new CLI command, no new dependency or data shape change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given todos "a" and "b" are stored, when `python3 todo.py clear` runs, then it prints `Cleared.`, exits 0, and `python3 todo.py list` then prints `No todos.`.
- AC-2 (G-1): Given no todos are stored, when `python3 todo.py clear` runs, then it prints `Cleared.` and exits 0.

## Must / deferred

- Must: AC-1, AC-2
- Deferred: none

## Assumptions

- Exit code 0; `clear` with extra arguments is a usage error (exit 2); README.md gets a line for the command.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Add `clear` command | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1, AC-2 | done when: `python3 -m unittest` passes and `python3 todo.py clear` prints `Cleared.`

## Redactions and hidden text

- none

## Author write access

yes (admin)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
