# Plan: 46

## Pipeline

`chore` (deps): upgrade the outdated dependencies in requirements.txt within their current major.

## Skipped

- po, ba, uiux, sa: chore

## Acceptance criteria

- AC-1 (G-1): Given requirements.txt pins `requests==2.31.0`, when the bump is done, then `requests` is at the newest 2.x on PyPI (2.34.2) in requirements.txt (no lockfile exists) and the test suite (`python3 -m unittest discover -s tests -t .`) passes.

## Must / deferred

- Must: AC-1
- Deferred: none (no majors)

## Facts

- CI files: `.github/workflows/ci.yml`, `.github/workflows/dante.yml`
- Manifests: `pyproject.toml` (no dependencies), `requirements.txt`; no lockfile
- dante_setup: true

## Assumptions

- Newest 2.x of `requests` on PyPI is 2.34.2.

## Open questions (defaults)

- none

## Tasks

- [x] T-1 Bump requests | owner: devops | files: requirements.txt | tests: python3 -m unittest discover -s tests -t . | covers: AC-1 | done when: the version is bumped by the package manager
- [x] T-2 Fix breakage from the bump | owner: dev | files: as needed | tests: python3 -m unittest discover -s tests -t . | covers: AC-1 | done when: the test suite passes (no change when nothing broke) (no change needed: suite passes after the bump)

## Redactions and hidden text

- none

## Author write access

yes (deniotokiari, issue author; the label was applied by a writer)

## Links

- intake: `intake.md` · project: `project.md` · status: `status.md`
