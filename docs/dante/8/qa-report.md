Verdict: PASS
Round: 1
Head: 5d9dfd9f617f7ffdf0c75ab6b142d454f6c6fa38

# QA report: 8

## Test plan

| AC-n | covered by | kind |
|---|---|---|
| AC-1..AC-13 | existing tests in tests/test_todo.py (11 tests) | automated |
| AC-1..AC-7, AC-9, AC-11, AC-12, AC-13 | manual CLI run in a temp dir (stdout, stderr, rc, file state) | agent-executed |
| AC-8 | code inspection: `open(path, "x")` in todo.py | agent-executed |
| AC-10 | existing add/list tests; usage on unknown command rc=2 on stderr | automated + agent-executed |

## Results

| AC-n | result | evidence |
|---|---|---|
| AC-1 | pass | 2 items: out.txt `[ ] buy milk$` `[x] call mum$`, stdout `exported 2 items to out.txt`, rc=0 |
| AC-2 | pass | cat -A shows no index prefix, newline-terminated |
| AC-3 | pass | missing todo.json: 0 bytes, `exported 0 items to out.txt`, rc=0 |
| AC-4 | pass | stderr `error: cannot export to out.txt: file already exists`, rc=1, content kept |
| AC-5 | pass | outdir refused, rc=1 |
| AC-6 | pass | usage on stderr, rc=2 |
| AC-7 | pass | `error: ... No such file or directory`, rc=1, no traceback, no dir created |
| AC-8 | pass | `open(path, "x")`; dangling symlink also refused |
| AC-9 | pass | cmp todo.json before/after identical |
| AC-10 | pass | unit tests; `bogus` gives usage, rc=2 |
| AC-11 | pass | rc=2, a.txt and b.txt not created |
| AC-12 | pass | `exported 1 item to o1.txt` |
| AC-13 | pass | failures print only to stderr (stdout empty in all failure cases above) |

## Suite

- `python3 -m unittest`: 11 tests OK, exit 0 (HEAD).
- Lint, build: N/A.
- No skipped, deleted or loosened tests in the diff (tests only added).

## Acceptance tests added

- none

## Findings

- none

## Risk focus

Overwrite protection (data loss) and error paths: existing file, directory, dangling symlink, missing parent, arg-count validation. Unwritable-permission case not run separately (same OSError branch as missing parent).
