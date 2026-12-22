# Tasks: 8

Ordered vertical slices; run `python3 -m unittest` after each.

- [x] T-1 Export success path, usage line and arg validation | owner: dev | files: todo.py, tests/test_todo.py | tests: tests/test_todo.py | covers: AC-1, AC-2, AC-3, AC-6, AC-9, AC-10, AC-11, AC-12 | done when: `python3 -m unittest` passes with tests for 2/1/0 items, missing todo.json, no-arg and two-arg usage (exit 2, empty stdout), unchanged todo.json, add/list regression and the updated usage text
- [x] T-2 Refuse existing targets and report OS errors via exclusive creation | owner: dev | files: todo.py, tests/test_todo.py | tests: tests/test_todo.py | covers: AC-4, AC-5, AC-7, AC-8, AC-13 | done when: `python3 -m unittest` passes with tests that an existing file keeps `keep me`, a directory is refused, `missing/out.txt` gives an error without traceback or file, stdout is empty on every failure, and the file is opened with mode "x"
- [x] T-3 Document export in README | owner: dev | files: README.md | tests: none | covers: AC-1 | done when: README Commands lists `python3 todo.py export <file>` with the line format and the no-overwrite rule

## Coverage

| AC | Task |
|---|---|
| AC-1 | T-1, T-3 |
| AC-2 | T-1 |
| AC-3 | T-1 |
| AC-4 | T-2 |
| AC-5 | T-2 |
| AC-6 | T-1 |
| AC-7 | T-2 |
| AC-8 | T-2 |
| AC-9 | T-1 |
| AC-10 | T-1 |
| AC-11 | T-1 |
| AC-12 | T-1 |
| AC-13 | T-2 |
