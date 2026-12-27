# Plan: 81

## Pipeline

`quick-fix`: one-line behavior change to the empty-list message, 1 AC, 1 task, no new dependency.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given no saved todos, when `python3 todo.py list` runs (or `render([])` is called), then it prints `No todos.` and exits 0.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- The code currently prints `nothing to do` for an empty list (not nothing); it is replaced by `No todos.` exactly, and the existing test and the README line are updated to match.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Print `No todos.` for an empty list | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1 | done when: `python3 -m unittest discover -s tests -t .` passes and `todo.py list` in an empty dir prints `No todos.`

## Redactions and hidden text

- none

## Author write access

yes (admin)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
