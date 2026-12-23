# Plan: 22

## Pipeline

`quick-fix`: one small output-format change in `render()`, 1 AC, 1 task, no new dependency or data shape change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given 10 items "a" to "j" none done, when `render` (`python3 todo.py list`) runs, then the first line is ` 1. [ ] a`, the tenth is `10. [ ] j`, and with 9 items the first line is still `1. [ ] a`.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- Width is the digit count of the item count, so 100+ items align too.
- Only `list` output changes; `add` output and `export` stay as they are.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Right-align item numbers in render() | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1 | done when: `python3 -m unittest` passes with new tests for 9 and 10 items

## Redactions and hidden text

- none

## Author write access

yes (issue author is the repository owner; events file empty, writer flag n/a)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
