# Architecture: 54

Both changes stay inside `todo.py` (stdlib only, no new dependency, no new component). Two ADRs are needed: a data-model change and a public CLI behavior change.

## ADR-1: Optional boolean `high` field on items

**Context**: Items are `{"text", "done"}` in `todo.json`. Slice 1 needs a per-item priority; existing files lack it (AC-5, AC-6).

**Options**:
- A. Optional boolean `high`, written by `add` (always, true/false), read with `it.get("high", False)`. No migration; legacy items stay valid. Cost: mixed shapes on disk until rewritten.
- B. One-time migration that rewrites `todo.json` with `high` on all items. Cost: extra code and a write on read; not needed.
- C. Priority as a string/enum (`"high"`). YAGNI: other levels are out of scope.

**Decision**: A. `add(text, high=False)` stores `{"text", "done", "high"}`. `main` treats `--high` as the option only when it is `argv[1]` right after `add`; text is the join of the rest (`add Pay --high` stays literal text, AC-9). Blank text after `--high` gives `error: item text is empty`, exit 2, before any load or save (AC-7). `render` adds `! ` after the done mark when `it.get("high", False)`. The usage string becomes `usage: todo.py add [--high] <text> | list | export <file>`.

**Consequences**: Backward compatible, no migration. Readers must always use `.get("high", False)`. A user item with text `! x` looks like a high item `x` (accepted, documented in README). Rolling back slice 1 leaves an extra ignored key in files, which is harmless.

## ADR-2: JSON export replaces plain-text export (slice 2)

**Context**: `export <file>` writes `[x] text` lines today. The intake asks for JSON with the priority flag on the same command. Q-1 is open; the default is "replace".

**Options**:
- A. Replace the plain-text body with JSON, no option. Simple; breaking for anyone parsing the old output.
- B. Add `--format` with text as default and JSON optional. More surface, and conflicts with AC-18 (`export out.txt` gives JSON).

**Decision**: A (Q-1 default). Build the body first, `json.dumps([{"text", "done", "high": it.get("high", False)} ...], indent=2)`, then `open(path, "x")` and write, so a serialization error never leaves an empty file. Keep the existing `FileExistsError` and `OSError` handling, the messages and exit 1, and the item/items rule. `indent=2` matches `save`. `ensure_ascii` stays default, so the file is ASCII-safe and round-trips (AC-17).

**Consequences**: Breaking change for plain-text consumers: CHANGELOG entry and README update. If Q-1 is answered "keep a text option", ADR-2 and tasks T-5 and T-6 are revisited. Slice 1 alone keeps plain-text export (AC-10), so slice 2 must merge after slice 1 and release as a breaking (minor) version.

## Checklist

- Fit: follows `load`/`save`/`render`/`export` in `todo.py`; no new libraries.
- KISS/YAGNI: one boolean, no format option, no migration.
- Security: N/A beyond existing behavior; export path is user-chosen, mode `x` prevents overwrite; text is only serialized by `json`, never evaluated.
- Data migration/compat: none needed (ADR-1); legacy files load and are saved as-is plus the new item.
- Error handling: blank text exit 2 before IO; export failures exit 1 with strerror; no partial file on serialization error (ADR-2).
- Observability: N/A (CLI, messages on stdout/stderr).
- Performance: N/A, a single `json.dumps` of 1000 items is far under the 2 s bound (AC-19).
- Docs impact: `README.md` (add, list, export, `!` caveat), `CHANGELOG.md` (Added in slice 1; Changed/breaking in slice 2). ADRs stay here: the project has no ADR folder.
