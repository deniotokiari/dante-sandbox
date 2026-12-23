# Intake: 22

## Problem

[dante-test] list: number width for 10+ items

When there are 10 or more items, `python3 todo.py list` should right-align the numbers so the items line up (` 1. …` … `10. …`). With fewer than 10 items the output stays as it is.

## Goals

- G-1: With 10 or more items, `list` right-aligns the item numbers to a common width; with fewer than 10 the output is unchanged · success signal: 10 items render as ` 1. [ ] a` … `10. [ ] j`

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- Width is the digit count of the item count, so 100+ items align too (same rule extended).
- Only `list` output changes; `add` output and `export` stay as they are.

## Open questions

- none
