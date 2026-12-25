# Plan: 29

## Pipeline

`release`: the intake asks to cut the next release of the repo.

Version: **0.1.1** (patch). The intake names no version; the only commit since the last tag `v0.1.0` is a dante init upgrade (CI/workflow pin), so the proposed level is patch.

Commits going in:
- dante(init): upgrade dante to pre-v0.1.0

## Skipped

- po: release
- ba: release
- uiux: release
- sa: release
- qa: release

## Acceptance criteria

- AC-1 (G-1): the version files say 0.1.1
- AC-2 (G-1): CHANGELOG.md has a [0.1.1] section with the changes since v0.1.0
- AC-3 (G-1): .dante/29/release-notes.md has version: 0.1.1, Upgrade notes and Rollback

## Must / deferred

- Must: AC-1, AC-2, AC-3
- Deferred: none

## Assumptions

- Version 0.1.1 (patch), as proposed by the release facts.

## Open questions (defaults)

- none

## Tasks

- [ ] T-1 Release files for v0.1.1 | owner: devops | files: pyproject.toml, CHANGELOG.md, .dante/29/release-notes.md | tests: none | covers: AC-1, AC-2, AC-3 | done when: the files say 0.1.1

## After the merge

a shell job tags v0.1.1 at the merge commit and creates the GitHub Release (Actions, with the `pull_request: closed` trigger); dante never publishes.

## Redactions and hidden text

- none

## Author write access

yes (issue author is the repo owner; no `writer` events present)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
