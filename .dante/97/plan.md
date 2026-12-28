# Plan: 97

## Pipeline

`quick-fix`: a single error-message wording change with its test.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given any list, when the user runs `python3 todo.py add ""`, then stderr is `error: the item text is empty`, stdout is empty, and the exit code is 2.
- AC-2 (G-1): Given the tests in `tests/test_todo.py` that check the blank-text error, when the suite runs, then they expect `error: the item text is empty\n` and the suite passes.

## Must / deferred

- Must: AC-1, AC-2
- Deferred: none

## Assumptions

- The message changes everywhere it is produced, so blank text and `add --high` with no text stay consistent; README's quoted message is updated to match.

## Open questions (defaults)

- none

## Tasks

- [x] T-1 Change the empty-text message and its tests | owner: dev | files: todo.py, tests/test_todo.py, README.md | tests: tests/test_todo.py | covers: AC-1, AC-2 | done when: `python3 todo.py add ""` prints `error: the item text is empty` to stderr with exit 2, and `python3 -m unittest discover -s tests` passes

## Redactions and hidden text

- none

## Author write access

yes

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
