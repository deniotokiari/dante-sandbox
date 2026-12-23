# Intake: 17

## Problem

[dante-test] list: show a count line after the items

After the items, `python3 todo.py list` should print one more line, `N items` (`1 item` for one). An empty list still prints `no items` only.

## Goals

- G-1: `python3 todo.py list` prints a final count line `N items` (`1 item` for one) after the items; an empty list prints `no items` only · success signal: list with 2 items ends with `2 items`; with 1 item ends with `1 item`; empty prints only `no items`

## Users

N/A (quick-fix)

## In scope / Out of scope

N/A (quick-fix)

## Assumptions

- The count line follows the items directly, with no blank line between.

## Open questions

- none
