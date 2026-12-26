# Plan: 56

## Pipeline

`feature`: slice S-2 of #54 (child run).

## Skipped

- po, ba, uiux, sa: slice S-2 of #54

## Acceptance criteria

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

- Must: AC-11 to AC-19
- Deferred: none

## Assumptions

- Parent `requirements.md` and `architecture.md` in `.dante/54/` are fixed; scope is this plan.
- Q-1 default of #54: JSON export replaces plain-text export.

## Open questions (defaults)

- none

## Tasks

- [x] T-5 JSON export replaces plain text (build body first, mode `x`) | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18, AC-19 | done when: unittest passes for JSON content, singular/plural message, empty, legacy, exists, missing dir, unicode, `.txt` target, 1000 items; old text-export test from T-3 updated
- [ ] T-6 Docs for JSON export: README export section, CHANGELOG Changed (breaking) | owner: dev | files: README.md, CHANGELOG.md | tests: none | covers: AC-11 | done when: README describes the JSON format and never-overwrite; CHANGELOG notes the breaking change

## Redactions and hidden text

- none

## Author write access

yes

## Links

- parent plan: `../54/plan.md` · requirements: `../54/requirements.md` · architecture: `../54/architecture.md`
- intake: `intake.md` · project: `project.md` · status: `status.md`
