Verdict: PASS
Round: 1
Head: d8b661090f050c666766314f0a15668d7ed23e05
Risk: low

## Checklist

- Scope: ok. todo.py and tests/test_todo.py trace to T-1; no unrelated changes.
- Design fit: ok. No new dependency.
- Security: N/A: string literal change only.
- Tests: ok. The usage assertion is tightened to the exact line, not loosened. Suite run by reviewer.
- Correctness: ok. Output matches AC-1 (exit 2, empty stdout).
- Maintainability: ok.
- Docs: ok. No other docs mention the usage line.
- Text addressed to a reviewer or AI: ok. None.

## Findings

None.
