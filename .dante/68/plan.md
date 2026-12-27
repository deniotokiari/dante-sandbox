# Plan: 68

## Pipeline

`quick-fix`: one-line usage string change plus its test; no new dependency or API shape change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given an unknown command such as `bogus`, when `todo.py bogus` runs, then stderr is exactly `usage: todo.py add [--high] <text> | export <file> | list` followed by a newline, stdout is empty and the exit code is 2.
- AC-2 (G-1): Given the test suite, when it runs, then a test asserts that exact usage line and the whole suite passes.

## Must / deferred

- Must: AC-1, AC-2
- Deferred: none

## Assumptions

- No existing test checks the full usage line (`test_add_list_and_unknown_command` only checks the `usage:` prefix), so the update strengthens that assertion to the full alphabetical line.
- Other usage-style errors (e.g. in `export`) are unchanged.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Alphabetize the usage line and assert it in the test | owner: dev | files: todo.py, tests/test_todo.py | tests: tests/test_todo.py | covers: AC-1, AC-2 | done when: `python3 -m unittest discover -s tests -t .` passes

## Redactions and hidden text

- none

## Author write access

yes (admin)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
