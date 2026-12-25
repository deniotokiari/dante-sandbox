# Plan: 45

## Pipeline

`chore` (ci): CI upkeep only: add one compile check to the existing ci workflow.

## Skipped

- po, ba, uiux, sa: chore

## Acceptance criteria

- AC-1 (G-1): Given the ci workflow, when it runs on push or pull request, then `python3 -m compileall -q .` runs in GitHub Actions and passes on this branch.

## Must / deferred

- Must: AC-1
- Deferred: none

## Assumptions

- The check is a step in the existing `test` job of `ci.yml`, not a new job.
- Actions never writes under `.github/`, so the change is staged as `.dante/45/ci/workflows/ci.yml` and a human moves it to `.github/workflows/ci.yml`.

## Open questions (defaults)

- none

## Facts

- CI: GitHub Actions, `.github/workflows/ci.yml` (tests), `.github/workflows/dante.yml`
- Manifests: `pyproject.toml`, `requirements.txt` (no lockfile)
- dante-setup composite: yes

## Tasks

- [x] T-1 Add compile check to ci | owner: devops | files: .dante/45/ci/workflows/ci.yml | tests: python3 -m compileall -q . | covers: AC-1 | done when: the check passes locally

## Redactions and hidden text

- none

## Author write access

yes

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
