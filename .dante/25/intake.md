# Intake: 25

## Problem

[dante-canary v0.1.0] add: reject empty text

`python3 todo.py add ""` (or only spaces) should print `error: text is empty` to stderr, exit 1, and not add an item.

## Goals

- G-1: `add` with empty or whitespace-only text prints `error: text is empty` to stderr, exits 1 and adds no item · success signal: `python3 todo.py add "  "` exits 1 and `list` is unchanged

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- Whitespace-only text means text that is empty after `strip()`; `add` with several arguments is checked on the joined text.

## Open questions

- none
