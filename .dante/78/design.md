# Design: 78

## Inventory

- No existing HTML, CSS, JS or design tokens (`project.md` UI: N/A). Nothing to reuse; `web/` does not exist yet.
- CLI wording convention (lowercase messages) in `todo.py` is not reused: the intake and AC fix the web copy ("Nothing to do", "Could not load todos").
- New tokens (system fonts, no external fonts or URLs per AC-12): font `system-ui, sans-serif`; text `#1a1a1a` on background `#ffffff`; muted/error text `#595959` and `#b00020` (both >= 4.5:1 on white); border `#767676`; focus outline `2px solid #0b57d0`; base size 16px; max width 40rem centered.

## Screens

### S-todos (serves AC-1 to AC-11)

Wireframe (single page `web/index.html`, siblings `style.css`, `app.js` or inline):

```
My todos                         <- h1
Filter [______________________]  <- label + text input
[ ] buy milk                     <- list row: read-only checkbox + text
[x] call mom
```

| state | what the user sees |
|---|---|
| loading | Title and filter box; list area empty (no message) until fetch resolves |
| success | Title, filter box, one row per item; checkbox checked iff `done` is true (missing `done` = unchecked); `high` ignored |
| empty (`[]`) | Title, filter box, text "Nothing to do" instead of rows |
| filter match | Only rows whose text contains the typed text (case-insensitive) are visible |
| filter no match (non-empty list) | Zero rows; "Nothing to do" not shown; no other message |
| filter blank or whitespace | All rows visible |
| error (missing, invalid JSON, not an array, `file://`) | Title and filter box remain; text "Could not load todos" in place of the list; no rows; no "Nothing to do" |
| long text | Row text wraps onto several lines; checkbox stays top-aligned with the first line; no horizontal scroll |
| HTML characters | Text shown literally (set via text content, never markup) |

Components: all new (no existing UI). `h1`, labelled `input type="text"`, `ul` of `li` each with a `label` wrapping a read-only checkbox and a text `span`, one status `p` for "Nothing to do" / "Could not load todos". Native elements only; no framework.

Checkbox read-only: not `disabled` (it is dimmed, low contrast). Use a normal checkbox with `aria-readonly="true"` and a click handler calling `preventDefault()`, so clicking never changes state (AC-2). Done rows may also show muted text, in addition to the checked box (no meaning by color alone).

## Copy

| key | text |
|---|---|
| page title (`<title>` and h1) | My todos |
| filter label | Filter |
| filter placeholder | Type to filter |
| empty state | Nothing to do |
| load error | Could not load todos |

## Accessibility

- Filter input has a visible `<label for>` "Filter"; placeholder is a hint only.
- Each checkbox is inside a `<label>` with its item text, so the name is the item text.
- Focus order: filter input, then (if focusable) checkboxes in list order; checkboxes do not change on Space or click.
- Visible focus outline on the input; contrast at least 4.5:1 for text.
- Status messages ("Nothing to do", "Could not load todos") are in a `p` with `role="status"` so they are announced; the list is a real `ul`.
- Done state is conveyed by the checkbox, not color alone.
- Responsive: single column, fluid width, usable down to 320px; `<meta name="viewport">` set.

## Open questions

none

## Checklist

N/A: multi-device breakpoints beyond fluid single column (project.md does not require them); dark mode; i18n.
