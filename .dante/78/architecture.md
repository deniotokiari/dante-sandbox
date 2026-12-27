# Architecture: 78

## ADR-1: Static page in `web/` with three plain files

**Context.** A new component (browser page) is added to a Python CLI repo with no frontend, no JS tooling and no build step (G-4, AC-12). `todo.py` is untouched (AC-14); the page reads `web/todos.json` produced by `todo.py export`.

**Options.**
1. Single `index.html` with inline CSS and JS: fewest files; harder to read and to test.
2. `index.html` + `style.css` + `app.js` (siblings, relative URLs): still no build, clearer separation, structure checkable by a Python test.
3. A framework or bundler: rejected (out of scope, violates G-4).

**Decision.** Option 2. `app.js` is a classic script (no modules, no `file://`-only tricks) that does `fetch("todos.json")`, validates the result is an array (else error state), renders with `textContent` / `createElement` (never `innerHTML`, AC-3), keeps the loaded array in memory and re-renders on `input` events (case-insensitive substring of trimmed query). Items are read defensively: `String(text)`, `done === true`. Checkbox: `click` handler calls `preventDefault()`, plus `aria-readonly="true"`. One `p role="status"` shows "Nothing to do" (loaded list empty) or "Could not load todos" (any fetch, non-2xx, parse or non-array error); a filter with no match shows neither. No external URLs. Sample `web/todos.json` is committed with the AC-1 data.

**Consequences.** No new dependency, no data-model or API change; `todo.json` storage unchanged. The page is a point-in-time copy (can be stale). It must be served over HTTP (`python3 -m http.server` in `web/`); `file://` shows the load error. No JS test tooling exists, so behaviour (AC-1 to AC-11) is verified by a manual checklist in the PR plus Python `unittest` checks of file structure and the sample data; adding Node tests would be a new dependency and is deferred.

## Checklist

- Fit: follows repo conventions (plain files, `unittest` in `tests/`).
- Security: untrusted item text rendered via `textContent`; no external resources; no secrets.
- Migration/compat: N/A (additive; old items without `done`/`high` handled).
- Error handling: single load-error state, wrapped in `try/catch`/`.catch`.
- Observability, performance: N/A (tens of items, client-side).
- Docs: README gains a short usage note (T-4).
