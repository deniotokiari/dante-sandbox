# Intake: 10

## Problem

`python3 todo.py list` should number items as `1.`, `2.`, … Check whether it already does; if it does, fix only what differs.

## Goals

- G-1: `list` numbers items starting at 1, each followed by a dot (`1.`, `2.`, …); change only what differs from this · success signal: `python3 todo.py list` with two items prints lines starting `1. ` and `2. `.

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- Current `render` in `todo.py` already uses `enumerate(items, 1)` with `{i}. `, so no production change is expected; only a regression test for multiple items is added.

## Open questions

- none
