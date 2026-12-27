# Intake: 78

## Problem

### As given

Web page to view todos

Add a small static web page, `web/index.html`, that shows the todo list stored by `todo.py` (read a `todos.json` file next to it): a title "My todos", a text box to filter items by text, each item with a checkbox showing whether it is done, and an empty-state message "Nothing to do" when the list is empty. Plain HTML, CSS and JavaScript, no build step.

### Problem statement

Todos can only be seen through the CLI. The owner wants a small read-only web page that displays the same list in a browser, with a way to filter by text and a clear empty state, built without any tooling.

## Goals

- G-1: A static page `web/index.html` displays the todo list read from `todos.json` next to it, with the title "My todos" · success signal: opening the page (served statically) with a sample `web/todos.json` shows the title and one row per item, each with a checkbox checked exactly when the item is done.
- G-2: The user can filter items by text · success signal: typing in the text box hides items whose text does not match; clearing it shows all items again.
- G-3: An empty list is communicated · success signal: with `[]` in `todos.json`, the page shows "Nothing to do".
- G-4: No build step or dependencies · success signal: the page consists of plain HTML, CSS and JavaScript only and works with no install or build command.

## Users

The todo list owner, who uses `todo.py` and wants to look at the list in a browser.

## In scope

- `web/index.html` (with inline or sibling plain CSS/JS files, no build).
- Title "My todos", filter text box, per-item checkbox reflecting done state, empty-state message "Nothing to do".
- Reading `web/todos.json` (the file produced by `todo.py export`).

## Out of scope

- Editing, adding, deleting or toggling items from the page (checkboxes only display state).
- Changes to `todo.py` storage (it keeps `todo.json`).
- Build tooling, frameworks, bundlers, package managers.
- Server or API; any live sync with `todo.json`.
- Showing the `high` priority flag (not requested).

## Assumptions

- The intake's `todos.json` differs from the file `todo.py` stores (`todo.json`, in cwd). Followed the intake: the page reads `web/todos.json`, produced by `todo.py export web/todos.json`.
- Checkboxes are read-only (display only).
- Filtering is case-insensitive substring match on item text.
- Page is served over HTTP (e.g. a static server), since browsers block `fetch` of local files from `file://`.
- If `todos.json` is missing or invalid, the behaviour is unspecified by the intake; treated as a minor edge for BA.

## Open questions

- Should the page read `web/todos.json` as the intake says, rather than `todo.json`? — default: yes, follow the intake (`web/todos.json`, as exported by `todo.py export`).

## MoSCoW

N/A

## User stories

N/A

## Checklist

- Each G-n has an observable success signal: done.
- Out of scope is explicit: done.
- N/A: MoSCoW (feature pipeline, 5 or fewer in-scope items), user stories (single outcome).
