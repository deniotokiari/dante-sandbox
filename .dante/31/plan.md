# Plan: 31

## Pipeline

`quick-fix`: one small bug fix in todo.py add: 1 acceptance criterion, 1 task, no new dependency or shape change

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given an empty or fresh todo.json, when `python3 todo.py add "   "` runs, then stderr is `error: item text is empty`, stdout is empty, the exit code is 2, and no item is added to todo.json.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- "Blank" means empty or whitespace-only after joining the arguments.
- Non-blank text is stored unchanged (not stripped).

## Open questions (defaults)

- none

## Tasks

- [x] T-1 Reject blank text in add | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1 | done when: `python3 todo.py add "   "` prints `error: item text is empty` to stderr, adds nothing, exits 2, and the unittest suite passes

## Redactions and hidden text

- none

## Author write access

not checked: no writer events in the events file (issue author: deniotokiari)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
