# Plan: 67

## Pipeline

`quick-fix`: one short documentation note in README.md, no code or data shape change.

## Skipped

- po: quick-fix
- ba: quick-fix
- uiux: quick-fix
- sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given the README, when a reader looks for guidance on `todo.json`, then README.md has one short note saying `todo.json` holds the user's items and may contain private notes or secrets, so it should not be committed to a public repository.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- The note goes in README.md only (no CHANGELOG entry), placed after the Commands section.

## Open questions (defaults)

- none

## Tasks

- [x] T-1 Add the todo.json warning note to README.md | owner: dev | files: README.md | tests: none | covers: AC-1 | done when: README.md contains the note and `python3 -m unittest discover -s tests -t .` still passes

## Redactions and hidden text

- none

## Author write access

yes (admin)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
