# Requirements: 8

## Flows

### Main

1. User runs `python3 todo.py export out.txt` in a directory with `todo.json`.
2. `out.txt` does not exist; the CLI loads the items and writes one line per item: `[x] text` if done, `[ ] text` if not, in stored order.
3. CLI prints `exported N items to <path>` on stdout (`exported 1 item to <path>` for one item) and exits 0.

### Alternative

- No `todo.json` or an empty list: `out.txt` is created empty, exit 0.

### Error

- Target path already exists: error message on stderr, exit non-zero, file untouched.
- `export` without a file argument: usage message on stderr, exit 2.
- Target cannot be written (missing parent directory, no permission): message on stderr, exit non-zero, no traceback.

## Edge cases

- Empty or missing input: no file argument gives usage and exit 2; empty list gives empty file, exit 0.
- Limits: item text with spaces is written verbatim after the box; a text containing a newline would span lines (not specified, see Assumptions).
- Invalid input: extra arguments after the file (`export a b`) are treated as a usage error (see Assumptions).
- Permissions: unwritable location gives error and non-zero exit.
- Concurrency: the check-then-write race on file existence is not guarded beyond using exclusive creation (see AC-8).
- External dependency failure: filesystem errors are reported, not raised.
- First run vs existing data: with no `todo.json`, behaves as an empty list. Existing `todo.json` is never modified by export.
- Existing path is a directory: counts as existing, refused.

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

## Impact

Affected: `main(argv)` in `todo.py` gains a branch, and the usage string should mention `export`. Existing `add`/`list` and the `todo.json` format are unchanged (regression AC-9, AC-10). Users: CLI users only. No data migration.

## Glossary

- export file: the plain-text file written by `export`, one line per item, `[x] text` or `[ ] text`.

## Assumptions

- Success prints a confirmation line on stdout, lowercase, no trailing period, matching the style of `added ...` (answer to uiux).
- Items are written in stored order, each line newline-terminated.
- Extra arguments to `export` are a usage error (exit 2).
- Item text is written verbatim; newlines inside text are not escaped.
- Text encoding is the platform default of the Python runtime, matching how `todo.json` is read and written.
- Existing paths of any type (file, directory, symlink) are refused.
- The usage line is updated to include `export <file>`.

## Open questions

none

## Checklist

N/A: NFRs for performance, accessibility and privacy (tiny local CLI, no personal data transmitted); permissions and roles beyond filesystem permissions.
