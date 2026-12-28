# Requirements: 94

## Flows

### Main

1. User runs `python3 todo.py last` in a directory whose `todo.json` holds one or more items.
2. The CLI loads the items and takes the last item in stored order (the newest, since `add` appends).
3. It prints that item's `text` alone on stdout and exits 0.

### Alternative

- Empty list (no `todo.json`, or `todo.json` holding `[]`, for example after `clear`): the CLI prints `No todos.` and exits 0.
- The newest item is done and/or high priority: the output is the same bare text.

### Error

- Extra arguments (`last extra`) do not match the exact-argv `last` command: the usage line goes to stderr and exit code is 2, like other commands.
- The usage line lists `last`.

## Edge cases

- Empty or missing input: no `todo.json` or `[]` gives `No todos.`, exit 0.
- Single item: that item is printed.
- Limits and boundaries: text containing spaces, unicode, or a leading `!` is printed as stored, with no index or markers.
- Invalid input: extra arguments give usage on stderr, exit 2.
- Permissions and roles: N/A, a local file with no roles.
- Concurrency: `last` only reads, so it writes nothing. Concurrent writers are not handled, as for other commands.
- Failure of external dependencies: none. A corrupt `todo.json` behaves as in `list` and `count` (unchanged, not in scope).
- First run vs existing data: the missing-file case returns `No todos.`. Existing items are never modified.

## Acceptance criteria

- AC-1 (G-1): Given an empty list, when the user runs `add "Buy milk"` then `add "Call Bob"` and then `python3 todo.py last`, then stdout is exactly `Call Bob` followed by a newline and the exit code is 0.
- AC-2 (G-1): Given a list with one item `Buy milk`, when the user runs `last`, then stdout is exactly `Buy milk` and the exit code is 0.
- AC-3 (G-1): Given a newest item added with `add --high "Pay rent"`, when the user runs `last`, then stdout is exactly `Pay rent`, with no `!`, index or done marker, and the exit code is 0.
- AC-4 (G-1): Given a list whose last item has `done: true` (text `Ship it`), when the user runs `last`, then stdout is exactly `Ship it` and the exit code is 0.
- AC-5 (G-2): Given no `todo.json` file exists, when the user runs `last`, then stdout is exactly `No todos.` and the exit code is 0.
- AC-6 (G-2): Given `todo.json` holds `[]` (for example after `clear`), when the user runs `last`, then stdout is exactly `No todos.` and the exit code is 0.
- AC-7 (G-1): Given a list with 2 items, when the user runs `last`, then `todo.json` is unchanged and a following `count` prints `2`.
- AC-8 (G-1): Given `last` is invoked with an extra argument (`python3 todo.py last extra`), when it runs, then stdout is empty, stderr holds the usage line, and the exit code is 2.
- AC-9 (G-1): Given any invocation that triggers the usage message (for example `python3 todo.py bogus`), when it runs, then the usage line on stderr contains `last` and the exit code is 2.
- AC-10 (G-1): Given the existing commands `add`, `list`, `export`, `clear` and `count`, when the user runs them after this change, then their output and exit codes are the same as before (regression).
- AC-11 (G-1): Given `README.md`, when this change is complete, then its command reference has a `last` bullet describing the output, including `No todos.` for an empty list.
- AC-12 (G-1): Given `tests/test_todo.py`, when `python3 -m unittest` runs, then it includes passing tests for a non-empty list (AC-1) and an empty list (AC-6).

## Impact

- Behavior: `main(argv)` gets a new `last` dispatch and the usage text changes. The usage line is observable on stderr, so tooling that matches it exactly would see the change (the risk is covered by AC-9).
- Data: none. `todo.json` is read only and its format is unchanged.
- Users: CLI users. Existing commands are unaffected (AC-10).
- Docs and tests: README and the unit tests are updated (AC-11, AC-12).

## Glossary

- newest item: the last item in the stored list order, which is the most recently added one because `add` appends.

## Assumptions

- Open questions adopted with their defaults: `last` prints text only, and it exits 0 on an empty list.
- "Newest" is the last stored item. Items have no timestamps.
- `last` prints the newest item whether or not it is done.
- `last` accepts no arguments, as `list`, `clear` and `count` do.
- The redacted credential line in the intake is not used and does not change scope.

## Open questions

- none (the two intake questions are closed by their defaults)

## Checklist

N/A: NFRs (the CLI is a local, instant file read, with no security, privacy, accessibility or compatibility impact beyond standard-library Python 3). Traceability: G-1 has AC-1..4, AC-7..12 and G-2 has AC-5..6, and every AC cites a goal.
