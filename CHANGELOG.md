# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- `add --high` marks an item as high priority; `list` shows it with a `! ` prefix. Existing items stay normal priority.

### Changed

- **Breaking:** `export <file>` now writes JSON (`[{"text", "done", "high"}, ...]`) instead of plain text lines, regardless of file extension, and prints `exported N items to <file>`. It still never overwrites an existing file.
- `list` prints `No todos.` when the list is empty.

## [0.1.1] - 2026-12-25

### Changed

- Upgrade dante to pre-v0.1.0: pin the caller workflow to a newer dante-ai revision and add the optional `pull_request: closed` trigger.

## [0.1.0] - 2026-12-24

### Added

- `todo.py`: a tiny todo list (the dante sandbox target).
