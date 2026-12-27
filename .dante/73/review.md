Verdict: PASS
Round: 1
Head: 27c7caf6f6c2326dd00ee0ecd5db67a35bfbd0d7
Risk: low

## Checklist

- Scope: ok (todo.py and tests/test_todo.py trace to T-1; usage string updated)
- Design fit: ok (follows the existing main() dispatch; no new dependency)
- Security: ok (no new input, file, network or exec paths)
- Tests: ok (covers 0, 1 and 3 items and the extra-argument usage error; 27 tests pass; none removed or loosened)
- Correctness: ok
- Maintainability: ok (the singular/plural logic duplicates export's, which is trivial)
- Text addressed to a reviewer or an AI: ok (none found)

## Findings

None.
