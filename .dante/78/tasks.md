# Tasks: 78

Ordered vertical slices; each leaves the repo passing `python3 -m unittest discover -s tests -t .`.

- [ ] T-1 Page skeleton: title, filter input, list render with read-only checkboxes, sample data | owner: dev | files: web/index.html, web/style.css, web/app.js, web/todos.json, tests/test_web.py | tests: tests/test_web.py | covers: AC-1, AC-2, AC-3, AC-4, AC-12, AC-13 | done when: tests/test_web.py passes (files exist, sample parses, no external URLs, no package manifest, no innerHTML) and manual: `python3 -m http.server` in web/ shows two rows, unchecked/checked, clicking does not toggle, `<b>x</b>` literal
- [ ] T-2 Filter by text (case-insensitive, trimmed, blank shows all) | owner: dev | files: web/app.js, tests/test_web.py | tests: tests/test_web.py | covers: AC-5, AC-6, AC-7 | done when: tests pass and manual: "milk" and "MILK" show only "buy milk"; clearing shows both
- [ ] T-3 Empty and error states in a `role="status"` paragraph | owner: dev | files: web/app.js, web/index.html, web/style.css, tests/test_web.py | tests: tests/test_web.py | covers: AC-8, AC-9, AC-10, AC-11 | done when: tests pass and manual: `[]` shows "Nothing to do"; missing file, `{oops` and `{"a":1}` show "Could not load todos"; filter "zzz" shows neither message
- [ ] T-4 README usage note (export to web/todos.json, serve over HTTP, file:// unsupported) | owner: dev | files: README.md | tests: none | covers: AC-13 | done when: README documents the three steps and the page copy
- [ ] T-5 Regression guard: `todo.py` untouched, suite and build pass | owner: dev | files: tests/test_web.py | tests: tests/test_web.py | covers: AC-14 | done when: `python3 -m unittest discover -s tests -t .` and `python3 -m compileall -q .` pass and `git diff main -- todo.py` is empty

## Coverage

| AC | task |
|---|---|
| AC-1 | T-1 |
| AC-2 | T-1 |
| AC-3 | T-1 |
| AC-4 | T-1 |
| AC-5 | T-2 |
| AC-6 | T-2 |
| AC-7 | T-2 |
| AC-8 | T-3 |
| AC-9 | T-3 |
| AC-10 | T-3 |
| AC-11 | T-3 |
| AC-12 | T-1 |
| AC-13 | T-1, T-4 |
| AC-14 | T-5 |
