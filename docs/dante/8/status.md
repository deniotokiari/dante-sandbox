---
dante_version: 0.1.0
pipeline: feature
reason: new command with several outcomes (format, existing-file behavior); issue asks for questions before planning
stage: in-review
roles_done: [po, ba, uiux, sa, dev, qa, reviewer]
skipped: []
pr: 9
qa_round: 1
review_round: 1
last_handled_at: 2026-12-22T22:58:38Z 7970975511
parent:
runs: [2026-12-22 plan, 2026-12-22 build]
---

## Questions

| Q-n | from | to | question | answer | status |
|---|---|---|---|---|---|
| Q-1 | po | human | Which export file format: (a) JSON in the same shape as todo.json, (b) plain text, one line per item such as `[x] text`, or (c) CSV with columns text,done? default: a (JSON) | b (plain text) | answered |
| Q-2 | po | human | If <file> already exists: (a) refuse with an error and exit non-zero, file untouched, (b) overwrite silently, or (c) refuse unless a `--force` flag is given? default: c | a (refuse; error, exit non-zero, file untouched) | answered |

## Deviations

- approve 7970901544 cancelled by later feedback
- plan feedback: Also print the count of exported items. (already covered by AC-1, AC-3, AC-12: stdout `exported N items to <path>`; no role re-run needed)

