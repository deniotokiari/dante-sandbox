# Plan: 8

## Pipeline

`feature`: new command with several outcomes (format, existing-file behavior); issue asks for questions before planning

## Skipped

- none

## Acceptance criteria

- AC-1 (G-1): Given `todo.json` holds `{"text": "buy milk", "done": false}` and `{"text": "call mum", "done": true}` and `out.txt` does not exist, when the user runs `python3 todo.py export out.txt`, then `out.txt` contains exactly the lines `[ ] buy milk` and `[x] call mum` in that order, stdout is exactly `exported 2 items to out.txt`, and the exit code is 0.
- AC-2 (G-1): Given a successful export, when the file is read, then lines carry no index prefix (not `1. [ ] buy milk`) and each line ends with a newline.
- AC-3 (G-1): Given `todo.json` holds `[]` or does not exist, when the user runs `python3 todo.py export out.txt`, then `out.txt` is created with zero bytes, stdout is exactly `exported 0 items to out.txt`, and the exit code is 0.
- AC-4 (G-2): Given `out.txt` exists containing `keep me`, when the user runs `python3 todo.py export out.txt`, then stderr has an error message naming `out.txt`, the exit code is non-zero, and `out.txt` still contains exactly `keep me`.
- AC-5 (G-2): Given the target path is an existing directory `outdir`, when the user runs `python3 todo.py export outdir`, then stderr has an error message, the exit code is non-zero, and the directory is unchanged.
- AC-6 (G-1): Given no file argument, when the user runs `python3 todo.py export`, then a usage message is printed to stderr, nothing is written to stdout, and the exit code is 2.
- AC-7 (G-1): Given the target is `missing/out.txt` and directory `missing` does not exist, when the user runs `python3 todo.py export missing/out.txt`, then stderr has an error message without a traceback, the exit code is non-zero, and no file is created.
- AC-8 (G-2): Given the target file does not exist at the start, when export writes it, then the file is created with exclusive creation so a file created concurrently is not overwritten.
- AC-9 (G-1): Given `todo.json` holds `[{"text": "a", "done": false}]`, when the user runs `python3 todo.py export out.txt`, then `todo.json` is byte-identical before and after.
- AC-10 (G-1): Given the existing commands, when the user runs `python3 todo.py add x` then `python3 todo.py list`, then output and exit codes are unchanged from before this change (regression); the usage text on unknown commands still exits 2 on stderr.
- AC-11 (G-1): Given `python3 todo.py export a.txt b.txt` (two arguments), when run, then a usage message is printed to stderr, the exit code is 2, and neither file is created.
- AC-12 (G-1): Given `todo.json` holds exactly one item and `out.txt` does not exist, when the user runs `python3 todo.py export out.txt`, then stdout is exactly `exported 1 item to out.txt` (singular), and the exit code is 0.
- AC-13 (G-2): Given any failed export (target exists, unwritable, or usage error), when the command runs, then nothing is written to stdout and no `exported` line appears.

## Must / deferred

- Must: all
- Deferred: none

## Assumptions

- Format: plain text, one line per item, `[x] text` or `[ ] text` (Q-1: b).
- Existing target (file, directory, symlink): refuse with error on stderr, non-zero exit, untouched (Q-2: a).
- Success prints `exported N items to <path>` on stdout; errors use an `error:` prefix on stderr.
- Empty or missing `todo.json` exports an empty file with exit 0.

## Open questions (defaults)

- none

## Tasks

See `tasks.md`:

- T-1 Export success path, usage line and arg validation
- T-2 Refuse existing targets and report OS errors via exclusive creation
- T-3 Document export in README

## Redactions and hidden text

- none

## Author write access

yes (deniotokiari, per events file)

## Links

- intake, project, status, requirements, design, architecture, tasks: all in `docs/dante/8/`
