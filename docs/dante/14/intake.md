# Intake: 14

## Problem

[dante-test] add: reject an empty item text

`python3 todo.py add ""` (or only spaces) currently adds an empty item. It should print `error: empty item` to stderr and exit 1 without changing the list.

## Goals

- G-1: `todo.py add` rejects empty or whitespace-only text with `error: empty item` on stderr and exit 1, leaving the list unchanged · success signal: running `python3 todo.py add "  "` exits 1 and the list is unchanged.

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- Text is joined from all arguments (as today) and checked after joining; "empty" means `text.strip() == ""`.
- With no text argument at all, the existing usage message stays as is.

## Open questions

- none
