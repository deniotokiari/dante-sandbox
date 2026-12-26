# Intake: 54

## Problem

### As given

Priority and export for todo

Add two things to todo.py, each releasable on its own and each its own slice:
1. Priority: `add --high <text>` marks an item high priority, and `list` shows it with a `!` prefix.
2. Export: `export <file>` writes all items as JSON, including the priority flag, so it builds on (1).

### Problem statement

Todo users cannot tell important items from others, and cannot export their list in a structured form. They want to flag an item as high priority when adding it and see it marked in `list`. They also want an export that machine-readably includes the priority flag. The two are separate slices: priority ships first and alone; JSON export depends on it.

## Goals

- G-1: Users can mark an item high priority at add time and see it flagged in the list · success signal: after `add --high <text>`, `list` prints that item with a `!` prefix, and items added without `--high` have no `!`.
- G-2: Users can export all items as JSON including the priority flag · success signal: `export <file>` writes a valid JSON file containing every item with its text, done state and priority flag.

## Users

People using the `todo.py` command line to manage a local `todo.json` list.

## In scope

- Slice 1 (G-1): `--high` option on `add`; priority stored per item; `!` prefix in `list`; existing items without the field are treated as not high.
- Slice 2 (G-2): `export <file>` writes JSON of all items including priority; depends on slice 1.
- Each slice releasable independently (slice 1 without slice 2).

## Out of scope

- Other priority levels, changing priority of existing items, sorting or filtering by priority.
- Importing JSON.
- Changes to `done` handling beyond including it in the export.

## Assumptions

- The existing plain-text `export <file>` is replaced by JSON export (the intake names the same command and asks for JSON); see project.md Gaps.
- The existing "never overwrites" behavior and exit code 1 on export failure are kept.
- Flag placement: `--high` comes before the text, as written.
- Priority is stored as a boolean field in `todo.json`; old files without it load as not high.
- The `!` prefix format is `! ` before the item text in `list` output, keeping the numbering; exact layout is for BA.

## Open questions

- Should JSON export replace the existing plain-text export outright (no format option)? default: yes, replace.

## MoSCoW

N/A: two in-scope slices, no product pipeline.

## User stories

- As a todo user I want to add an item with `--high` so that important work stands out in `list`.
- As a todo user I want to export all items as JSON including priority so that I can use the list in other tools.

## Checklist

- Each G-n has an observable success signal: yes.
- Out of scope explicit: yes.
- N/A: MoSCoW (not triggered).
