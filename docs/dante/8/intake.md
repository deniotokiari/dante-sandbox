# Intake: 8

## Problem

### As given

[dante-test] export: add "export <file>" to todo.py

Add a command `python3 todo.py export <file>` that writes the to-do items to a file. The file format and what happens when the file already exists are open: ask about them before planning.

### Problem statement

Users can add and list to-do items, but cannot get them out of `todo.json` into a file of their choosing. They want `python3 todo.py export <file>` to write the current items to that file. Two decisions are open and must be answered before planning: the output file format, and the behavior when the target file already exists.

## Goals

- G-1: Users can export all to-do items to a named file as plain text · success signal: after `python3 todo.py export out.txt`, the file exists with one line per item in the form `[x] text` (done) or `[ ] text` (not done).
- G-2: Existing files are never overwritten · success signal: running export onto an existing path prints an error to stderr, exits non-zero, and the file's contents are unchanged.

## Users

People using the `todo.py` CLI from a shell.

## In scope

- New `export <file>` subcommand in `todo.py`, with usage error (stderr, exit 2) when the argument is missing.
- Writing all items as plain text, one line per item, `[x] text` for done and `[ ] text` for not done (Q-1: b).
- If the target file exists: refuse with an error, exit non-zero, leave the file untouched (Q-2: a).

## Out of scope

- Import of exported files.
- Filtering or selecting items to export.
- Other formats (JSON, CSV) and format flags.
- Overwriting an existing file, including a `--force` flag.
- Changes to `add`, `list` or the `todo.json` storage format.

## Assumptions

- The export reflects the items currently in `todo.json` in the cwd.
- An empty list exports successfully as an empty file (exit 0).
- The unmarked box for not-done items is `[ ]` (space), the natural counterpart of `[x]`.
- Success exits 0; failures (e.g. unwritable path) exit non-zero with a message on stderr.

## Open questions

None open.

- Q-1 (resolved): plain text, one line per item such as `[x] text`.
- Q-2 (resolved): refuse with an error and exit non-zero if the file exists; file untouched.

## MoSCoW

N/A

## User stories

N/A

## Checklist

- Each G-n has an observable success signal: done.
- Out of scope is explicit: done.
- N/A: MoSCoW (5 or fewer in-scope items, feature pipeline), user stories (single outcome).
