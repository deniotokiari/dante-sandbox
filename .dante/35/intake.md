# Intake: 35

## Problem

add keeps surrounding spaces

`python3 todo.py add "  buy milk  "` stores the text with its leading and trailing spaces. It should store `buy milk` (trimmed) and print `added <n>. buy milk`.

## Goals

- G-1: `add` trims leading and trailing whitespace before storing and printing the item · success signal: `add "  buy milk  "` prints `added 1. buy milk` and `todo.json` holds `buy milk`

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- Blank-text rejection (`error: item text is empty`, exit 2) stays as is.
- The existing test `test_add_non_blank_text_unchanged` asserts the old behavior and is updated.

## Open questions

- none
