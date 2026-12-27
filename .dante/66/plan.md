# Plan: 66

## Pipeline

`quick-fix`: one-string change in `todo.py` plus its test and README line; 1 criterion, 1 task, no new dependency.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given no saved items, when `todo.py list` runs (or `render([])` is called), then it prints `nothing to do` and exits 0, and `no items yet` appears nowhere.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- The README line documenting the old message is updated too.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Change empty-list message | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1 | done when: `python3 -m unittest` passes with the new message

## Redactions and hidden text

- none

## Author write access

yes (admin)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
