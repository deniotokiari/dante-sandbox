# Intake: 8

## Problem

### As given

[dante-test] export: add "export <file>" to todo.py

Add a command `python3 todo.py export <file>` that writes the to-do items to a file. The file format and what happens when the file already exists are open: ask about them before planning.

### Problem statement

Users can add and list to-do items, but cannot get them out of `todo.json` into a file of their choosing. They want `python3 todo.py export <file>` to write the current items to that file. Two decisions are open and must be answered before planning: the output file format, and the behavior when the target file already exists.

## Goals

- G-1: Users can export all to-do items to a named file · success signal: after `python3 todo.py export out.<ext>`, the file exists and contains every item's text and done state.
- G-2: Existing-file behavior is defined and predictable · success signal: running export onto an existing path behaves as the chosen policy (see Q-2) and an observable exit code or message tells the user what happened.

## Users

People using the `todo.py` CLI from a shell.

## In scope

- New `export <file>` subcommand in `todo.py`, with usage error (stderr, exit 2) when the argument is missing.
- Writing all items (text and done) in the chosen format.
- Defined behavior when the file already exists.

## Out of scope

- Import of exported files.
- Filtering or selecting items to export.
- Multiple formats in one command (format flags), unless chosen in Q-1.
- Changes to `add`, `list` or the `todo.json` storage format.

## Assumptions

- The export reflects the items currently in `todo.json` in the cwd.
- An empty list exports successfully as an empty file or empty collection in the chosen format.
- Success exits 0; failures (e.g. unwritable path) exit non-zero with a message on stderr.

## Open questions

- Q-1: Which file format? Options: (a) JSON, same shape as `todo.json`; (b) plain text, one line per item such as `[x] text`; (c) CSV with `text,done` — default: (a) JSON.
- Q-2: If the target file already exists? Options: (a) refuse with an error and exit non-zero, leaving the file untouched; (b) overwrite silently; (c) overwrite only with a `--force` flag, otherwise refuse — default: (c).

## MoSCoW

N/A

## User stories

N/A

## Checklist

- Each G-n has an observable success signal: done.
- Out of scope is explicit: done.
- N/A: MoSCoW (5 or fewer in-scope items, feature pipeline), user stories (single outcome).
