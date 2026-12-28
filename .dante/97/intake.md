# Intake: 97

## Problem

Fix the empty-text error message

In `todo.py`, `add ""` prints `error: item text is empty`. It should print `error: the item text is empty`. Update its test too.

## Goals

- G-1: `todo.py add ""` prints `error: the item text is empty` · success signal: stderr of `python3 todo.py add ""` is `error: the item text is empty` and the test suite passes

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- The same message is used for all blank text (whitespace-only, and `add --high` without text), and the tests at tests/test_todo.py lines 148 and 175 and the README line that quote it are updated too.

## Open questions

- none
