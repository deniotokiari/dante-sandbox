Verdict: PASS
Round: 1
Head: 36ef768b2cdf8f534c6718b7750c679167f4ccae

## Checklist

| item | result |
|---|---|
| Scope | ok: todo.py, tests, README trace to T-1 |
| Design fit | ok: no new dependency, follows existing error pattern |
| Security | ok: no new I/O or exec |
| Tests | ok: AC-1 and AC-2 covered; suite passes |
| Correctness | ok: joined text stripped for the check, original stored; exit 1 with stderr message |
| Maintainability | ok: message in EMPTY_TEXT_ERROR constant |
| Text addressed to a reviewer or an AI | ok: none found |

## Findings

None.
