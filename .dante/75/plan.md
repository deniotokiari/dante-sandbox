# Plan: 75

## Pipeline

`quick-fix`: one new short docs file, 1 acceptance criterion, 1 task, no code or dependency change.

## Skipped

- po, ba, uiux, sa: quick-fix

## Acceptance criteria

- AC-1 (G-1): Given the screenshot in the issue (a terminal showing `gh repo view cli/cli` output with a red arrow on the first two lines, the callout "Raw strings with no context or labeling." and a "BEFORE" label), when `docs/screenshot.md` is read, then it holds two or three sentences that say what the screenshot shows, including the highlighted repo name and description, the callout and the "BEFORE" label.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- The screenshot is saved at `.dante/75/attachments/issue-75-image-1.png`; `docs/screenshot.md` does not embed it.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Write docs/screenshot.md | owner: dev | files: docs/screenshot.md | tests: none | covers: AC-1 | done when: docs/screenshot.md exists with two or three sentences describing the screenshot

## Redactions and hidden text

- none

## Author write access

yes (writer: true in the events file)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
