# Tasks: 54

Two releasable slices: S-1 priority, then S-2 JSON export. Tests run with `python3 -m unittest discover -s tests -t .`.

- [ ] T-1 `add --high`: parse option, store `high`, usage text | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-1, AC-3, AC-7, AC-9 | done when: unittest passes for add --high, plain add, blank text exit 2, `add Pay --high` literal
- [ ] T-2 `list` shows `! ` prefix, legacy items read as not high | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-2, AC-4, AC-5, AC-6, AC-8 | done when: unittest passes for high, mixed, done+high and legacy list output
- [ ] T-3 Regression test: plain-text export unchanged in slice 1 | owner: dev | files: tests/test_todo.py | tests: tests/test_todo.py | covers: AC-10 | done when: unittest passes for text export of normal and high items
- [ ] T-4 Docs for priority: README add/list and `!` caveat, CHANGELOG Added | owner: dev | files: README.md, CHANGELOG.md | tests: none | covers: AC-2 | done when: README documents `add --high` and `! ` prefix; CHANGELOG Unreleased lists it
- [ ] T-5 JSON export replaces plain text (build body first, mode `x`) | owner: dev | files: todo.py | tests: tests/test_todo.py | covers: AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18, AC-19 | done when: unittest passes for JSON content, singular/plural message, empty, legacy, exists, missing dir, unicode, `.txt` target, 1000 items; old text-export test from T-3 updated
- [ ] T-6 Docs for JSON export: README export section, CHANGELOG Changed (breaking) | owner: dev | files: README.md, CHANGELOG.md | tests: none | covers: AC-11 | done when: README describes the JSON format and never-overwrite; CHANGELOG notes the breaking change

## Slices

- S-1 Priority flag | tasks: T-1, T-2, T-3, T-4 | depends on: none
- S-2 JSON export | tasks: T-5, T-6 | depends on: S-1

## Coverage

| AC | task |
|---|---|
| AC-1 | T-1 |
| AC-2 | T-2, T-4 |
| AC-3 | T-1 |
| AC-4 | T-2 |
| AC-5 | T-2 |
| AC-6 | T-2 |
| AC-7 | T-1 |
| AC-8 | T-2 |
| AC-9 | T-1 |
| AC-10 | T-3 |
| AC-11 | T-5, T-6 |
| AC-12 | T-5 |
| AC-13 | T-5 |
| AC-14 | T-5 |
| AC-15 | T-5 |
| AC-16 | T-5 |
| AC-17 | T-5 |
| AC-18 | T-5 |
| AC-19 | T-5 |

Every task covers an AC (T-1..T-6 above); none is `enabling`.
