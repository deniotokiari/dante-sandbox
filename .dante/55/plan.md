# Plan: 55

## Pipeline

`feature` (child run): slice S-1 of #54.

## Skipped

- po, ba, uiux, sa: slice S-1 of #54 (parent artifacts in `.dante/54/` are fixed)

## Acceptance criteria

- AC-1 (G-1): Given an empty list, when the user runs `add --high Pay rent`, then stdout is `added 1. Pay rent`, exit code 0, and `todo.json` holds one item `{"text": "Pay rent", "done": false, "high": true}`.
- AC-2 (G-1): Given the list holds a high item "Pay rent" at position 1, when the user runs `list`, then the output line is `1. [ ] ! Pay rent`.
- AC-3 (G-1): Given an empty list, when the user runs `add Buy milk`, then the item is stored with `"high": false` and `list` prints `1. [ ] Buy milk` with no `!`.
- AC-4 (G-1): Given a list with a high item "Pay rent" and normal item "Buy milk", when the user runs `list`, then the output is exactly `1. [ ] ! Pay rent` and `2. [ ] Buy milk` on separate lines, numbering unchanged.
- AC-5 (G-1): Given a `todo.json` containing `[{"text": "Old", "done": false}]` (no priority field), when the user runs `list`, then it prints `1. [ ] Old` with no `!` and exit 0.
- AC-6 (G-1): Given a legacy item as in AC-5, when the user runs `add --high New`, then the list shows `1. [ ] Old` and `2. [ ] ! New`.
- AC-7 (G-1): Given any list, when the user runs `add --high` or `add --high    ` (no usable text), then stderr is `error: item text is empty`, exit code 2, and `todo.json` is unchanged.
- AC-8 (G-1): Given a high item that is done, when the user runs `list`, then the line shows both marks as `1. [x] ! Pay rent`.
- AC-9 (G-1): Given the user runs `add Pay --high`, when the list is shown, then the item text is `Pay --high`, stored with `"high": false`, and printed `1. [ ] Pay --high`.
- AC-10 (G-1): Given slice 1 is released without slice 2, when the user runs `export out.txt` on a list of `[ ] Buy milk`, then the existing plain-text export behavior is unchanged (regression); the written line for a high item has no priority marker required.

## Must / deferred

- Must: AC-1 to AC-10
- Deferred: AC-11 to AC-19 (slice S-2, #56)

## Assumptions

- Parent decisions apply: `--high` counts only as the first argument after `add`; legacy items read as not high; plain-text export stays unchanged in this slice.

## Open questions (defaults)

- none

## Tasks

- [x] T-1 `add --high`: parse option, store `high`, usage text | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-1, AC-3, AC-7, AC-9 | done when: unittest passes for add --high, plain add, blank text exit 2, `add Pay --high` literal
- [x] T-2 `list` shows `! ` prefix, legacy items read as not high | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-2, AC-4, AC-5, AC-6, AC-8 | done when: unittest passes for high, mixed, done+high and legacy list output
- [x] T-3 Regression test: plain-text export unchanged in slice 1 | owner: dev | files: tests/test_todo.py | tests: tests/test_todo.py | covers: AC-10 | done when: unittest passes for text export of normal and high items
- [ ] T-4 Docs for priority: README add/list and `!` caveat, CHANGELOG Added | owner: dev | files: README.md, CHANGELOG.md | tests: none | covers: AC-2 | done when: README documents `add --high` and `! ` prefix; CHANGELOG Unreleased lists it

## Redactions and hidden text

- none

## Author write access

yes (issue author is the dante app; parent author was a writer)

## Links

- parent plan: `.dante/54/plan.md` · requirements: `.dante/54/requirements.md` · architecture: `.dante/54/architecture.md` · intake: `intake.md` · project: `project.md` · status: `status.md`
