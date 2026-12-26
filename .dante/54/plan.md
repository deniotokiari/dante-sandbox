# Plan: 54

## Pipeline

`feature`: new behavior in an existing CLI (priority flag, JSON export) with two outcomes and two slices.

## Skipped

- none (po, ba, uiux, sa all ran)

## Slices

- S-1 Priority flag | tasks: T-1, T-2, T-3, T-4 | depends on: none → #55
- S-2 JSON export | tasks: T-5, T-6 | depends on: S-1 → #56

Approving creates one issue per slice (no `dante` label); each child then gets its own plan and PR.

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
- AC-11 (G-2): Given items "Pay rent" (high, not done) and "Buy milk" (normal, done), when the user runs `export out.json` and out.json does not exist, then the file parses as JSON equal to `[{"text": "Pay rent", "done": false, "high": true}, {"text": "Buy milk", "done": true, "high": false}]`, stdout is `exported 2 items to out.json`, exit 0.
- AC-12 (G-2): Given exactly one item, when the user runs `export out.json`, then stdout is `exported 1 item to out.json`.
- AC-13 (G-2): Given an empty or missing `todo.json`, when the user runs `export out.json`, then out.json contains the JSON `[]`, stdout is `exported 0 items to out.json`, exit 0.
- AC-14 (G-2): Given a legacy item without a priority field, when exported, then it appears with `"high": false`.
- AC-15 (G-2): Given `out.json` already exists with content "keep", when the user runs `export out.json`, then stderr is `error: cannot export to out.json: file already exists`, exit code 1, and the file content is still "keep".
- AC-16 (G-2): Given the target directory does not exist, when the user runs `export nodir/out.json`, then stderr starts with `error: cannot export to nodir/out.json:`, exit code 1, and no file is created.
- AC-17 (G-2): Given an item text containing quotes and unicode, e.g. `Say "hi" café`, when exported, then `json.load` of the file returns the identical text.
- AC-18 (G-2): Given slice 2 is released, when the user runs `export out.txt`, then the file contains JSON (no plain-text format option exists), per the Q-1 default.
- AC-19 (G-2): Given a list of 1000 items, when the user runs `export out.json`, then it completes in under 2 seconds and the file holds 1000 entries.

## Must / deferred

- Must: AC-1 to AC-19
- Deferred: none (out of scope: other priority levels, changing priority, sorting/filtering, import)

## Assumptions

- JSON export replaces the existing plain-text export (breaking change, noted in CHANGELOG/README).
- `--high` counts only as the first argument after `add`; priority is an optional boolean `high` field, old files read as not high.
- A user-typed item starting with `! ` prints like a high item (accepted, documented in README).

## Open questions (defaults)

- Q-1: Should JSON export replace the existing plain-text export outright, with no format option? default: yes, replace

## Tasks

Tasks are in `tasks.md`:

- [ ] T-1 `add --high`: parse option, store `high`, usage text | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-1, AC-3, AC-7, AC-9 | done when: unittest passes for add --high, plain add, blank text exit 2, `add Pay --high` literal
- [ ] T-2 `list` shows `! ` prefix, legacy items read as not high | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-2, AC-4, AC-5, AC-6, AC-8 | done when: unittest passes for high, mixed, done+high and legacy list output
- [ ] T-3 Regression test: plain-text export unchanged in slice 1 | owner: dev | files: tests/test_todo.py | tests: tests/test_todo.py | covers: AC-10 | done when: unittest passes for text export of normal and high items
- [ ] T-4 Docs for priority: README add/list and `!` caveat, CHANGELOG Added | owner: dev | files: README.md, CHANGELOG.md | tests: none | covers: AC-2 | done when: README documents `add --high` and `! ` prefix; CHANGELOG Unreleased lists it
- [ ] T-5 JSON export replaces plain text (build body first, mode `x`) | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18, AC-19 | done when: unittest passes for JSON content, singular/plural message, empty, legacy, exists, missing dir, unicode, `.txt` target, 1000 items; old text-export test from T-3 updated
- [ ] T-6 Docs for JSON export: README export section, CHANGELOG Changed (breaking) | owner: dev | files: README.md, CHANGELOG.md | tests: none | covers: AC-11 | done when: README describes the JSON format and never-overwrite; CHANGELOG notes the breaking change

## Redactions and hidden text

- none

## Author write access

yes (issue author deniotokiari, writer)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md` · requirements: `requirements.md` · design: `design.md` · architecture: `architecture.md` · tasks: `tasks.md`
