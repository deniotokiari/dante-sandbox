# Plan: 94

## Pipeline

`feature`: new CLI command (`last`) in an existing product

## Skipped

- stitch: no GUI screens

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

## Must / deferred

- Must: all
- Deferred: none

## Assumptions

- Open questions adopted with defaults: `last` prints text only; exits 0 on an empty list.
- "Newest" is the last stored item (no timestamps).
- Redacted credential line in the issue is unrelated and out of scope.

## Open questions (defaults)

- none

## Tasks

Tasks live in [tasks.md](tasks.md).

- T-1 Add `last` command, usage line and unit tests
- T-2 Document `last` in README command reference

## Redactions and hidden text

- hidden-text x1
- secret-assignment x1

## Author write access

yes

## Links

- intake: `intake.md` · requirements: `requirements.md` · design: `design.md` · architecture: `architecture.md` · tasks: `tasks.md` · project: `project.md` · status: `status.md`
