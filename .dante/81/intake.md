# Intake: 81

## Problem

list: say when there are no todos

When there are no todos, `python3 todo.py list` should print `No todos.` instead of printing nothing. (Canary for dante-ai v0.4.0.)

## Goals

- G-1: With no todos, `python3 todo.py list` prints `No todos.` · success signal: the updated test passes and the command prints `No todos.`

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- The code currently prints `nothing to do` for an empty list (not nothing); the issue's target text `No todos.` is used exactly, and the existing test and README line are updated to match.

## Open questions

- none
