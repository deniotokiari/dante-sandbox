# Intake: 85

## Problem

Add a clear command

Add `python3 todo.py clear`: it removes every todo and prints `Cleared.`. (Canary for the auto-merge gate fix, dante-ai v0.4.0.)

## Goals

- G-1: `python3 todo.py clear` removes every todo and prints `Cleared.` · success signal: after running it, `list` prints `No todos.` and the command's output is `Cleared.`

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- Exit code 0; works with no existing todos (prints `Cleared.`); extra arguments after `clear` are a usage error.
- README.md documents the new command.

## Open questions

- none
