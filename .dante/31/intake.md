# Intake: 31

## Problem

add accepts blank text

`python3 todo.py add "   "` adds an item with blank text. It should print `error: item text is empty` to stderr, add nothing, and exit 2.

## Goals

- G-1: `todo.py add` rejects blank text with `error: item text is empty` on stderr, adds nothing, exits 2 · success signal: `python3 todo.py add "   "` exits 2 and todo.json is unchanged

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- "Blank" means empty or whitespace-only after joining the arguments.
- Non-blank text is stored unchanged (not stripped).

## Open questions

- none
