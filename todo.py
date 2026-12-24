"""A tiny to-do list CLI. Items are stored in todo.json next to the current directory."""
import json
import sys
from pathlib import Path

STORE = Path("todo.json")
EMPTY_TEXT_ERROR = "error: text is empty"


def load() -> list:
    return json.loads(STORE.read_text()) if STORE.exists() else []


def save(items: list) -> None:
    STORE.write_text(json.dumps(items, indent=2))


def add(text: str) -> str:
    items = load()
    items.append({"text": text, "done": False})
    save(items)
    return f"added {len(items)}. {text}"


def render(items: list) -> str:
    if not items:
        return "no items"
    return "\n".join(f"{i}. [{'x' if it['done'] else ' '}] {it['text']}" for i, it in enumerate(items, 1))


def export(path: str) -> int:
    items = load()
    try:
        with open(path, "x") as f:
            for it in items:
                f.write(f"[{'x' if it['done'] else ' '}] {it['text']}\n")
    except FileExistsError:
        print(f"error: cannot export to {path}: file already exists", file=sys.stderr)
        return 1
    except OSError as e:
        print(f"error: cannot export to {path}: {e.strerror}", file=sys.stderr)
        return 1
    n = len(items)
    print(f"exported {n} {'item' if n == 1 else 'items'} to {path}")
    return 0


def main(argv: list) -> int:
    if len(argv) >= 2 and argv[0] == "add":
        text = " ".join(argv[1:])
        if not text.strip():
            print(EMPTY_TEXT_ERROR, file=sys.stderr)
            return 1
        print(add(text))
        return 0
    if argv == ["list"]:
        print(render(load()))
        return 0
    if len(argv) == 2 and argv[0] == "export":
        return export(argv[1])
    print("usage: todo.py add <text> | list | export <file>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
