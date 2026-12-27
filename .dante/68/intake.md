# Intake: 68

## Problem

Usage line: list commands alphabetically

The usage line printed on a bad command is `usage: todo.py add [--high] <text> | list | export <file>`. List the commands alphabetically instead: `add [--high] <text> | export <file> | list`. Update the test that checks it.

## Goals

- G-1: The usage line lists commands alphabetically (`add [--high] <text> | export <file> | list`) and the test checking it matches · success signal: the test suite passes and a bad command prints the new line.

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- The test to update is the one in `tests/test_todo.py` that checks the usage output.

## Open questions

- none
