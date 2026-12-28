# Intake: 94

## Problem

### As given

Add `python3 todo.py last`: it prints the text of the newest todo, or `No todos.` when the list is empty.

The demo account's password: [redacted: secret-assignment]

- 

### Problem statement

Users of the todo CLI have no quick way to see the most recently added todo. They want a `last` command that prints that todo's text, and prints `No todos.` when there are no todos. The credential line in the intake is redacted and unrelated to this feature; it is not used.

## Goals

- G-1: `python3 todo.py last` prints the text of the newest todo · success signal: after adding items A then B to an empty list, `python3 todo.py last` prints exactly B's text and exits 0.
- G-2: `python3 todo.py last` reports an empty list · success signal: with no items stored, `python3 todo.py last` prints exactly `No todos.` and exits 0.

## Users

Users of the `todo.py` command-line tool who run it from a directory holding a `todo.json` file (and anyone writing tests or docs for the CLI).

## In scope

- New `last` command in `todo.py`, dispatched in `main(argv)` like the existing commands, printing the text of the newest item.
- Empty-list output `No todos.` for the `last` command.
- Usage line in `todo.py` lists `last`.
- `README.md` command reference gets a `last` bullet, per the existing convention that README documents each command.
- Unit tests in `tests/test_todo.py` covering the non-empty and empty cases.

## Out of scope

- Any other new command, flag or option (for example `last --done` or `last -n N`).
- Changing the stored item format in `todo.json` (no timestamps or sequence numbers are added).
- Changing the output of existing commands.
- Credential handling of any kind; the redacted line in the intake is not part of this work.
- CHANGELOG or version bump, unless the project's release process requires it (not decided here).

## Assumptions

- "Newest" means the item added most recently, which is the last item in the stored list order, since `add` appends and items carry no timestamp.
- `last` prints the text of the newest item whether or not it is marked done.
- Output is the bare item text on stdout, with no index, priority marker or done marker, matching the intake's wording.
- Exit code is 0 for both the non-empty and empty cases, since the intake defines no error case.
- The credential line in the intake is a redaction artifact and does not change scope.

## Open questions

- Should `last` print the item's text only, or also mark it high priority or done? (default: text only, as the intake states)
- Should `last` on an empty list exit 0 or a non-zero code? (default: exit 0)

## MoSCoW

N/A: not the `product` pipeline and 5 or fewer in-scope items.

## User stories

N/A: single outcome, no multi-outcome intake.

## Checklist

- Each `G-n` has an observable success signal: applied (G-1, G-2).
- Out of scope is as explicit as In scope: applied.
- MoSCoW present if triggered: N/A (not triggered).
- User stories present if triggered: N/A (not triggered).
