"""A tiny to-do list CLI. Items are stored in todo.json next to the current directory."""
import json
import sys
from pathlib import Path

STORE = Path("todo.json")


def load() -> list:
    return json.loads(STORE.read_text()) if STORE.exists() else []


def save(items: list) -> None:
    STORE.write_text(json.dumps(items, indent=2))


def add(text: str, high: bool = False) -> str:
    items = load()
    text = text.strip()
    items.append({"text": text, "done": False, "high": high})
    save(items)
    return f"added {len(items)}. {text}"


def render(items: list) -> str:
    if not items:
        return "No todos."
    return "\n".join(
        f"{i}. [{'x' if it['done'] else ' '}] {'! ' if it.get('high', False) else ''}{it['text']}"
        for i, it in enumerate(items, 1)
    )


def export(path: str) -> int:
    items = [
        {"text": it["text"], "done": it["done"], "high": it.get("high", False)}
        for it in load()
    ]
    body = json.dumps(items, indent=2, ensure_ascii=False)
    try:
        with open(path, "x", encoding="utf-8") as f:
            f.write(body)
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
        high = argv[1] == "--high"
        text = " ".join(argv[2:] if high else argv[1:])
        if not text.strip():
            print("error: the todo text is empty", file=sys.stderr)
            return 2
        print(add(text, high))
        return 0
    if argv == ["list"]:
        print(render(load()))
        return 0
    if len(argv) == 2 and argv[0] == "export":
        return export(argv[1])
    if argv == ["clear"]:
        save([])
        print("Cleared.")
        return 0
    if argv == ["count"]:
        print(len(load()))
        return 0
    if argv == ["last"]:
        items = load()
        print(items[-1]["text"] if items else "No todos.")
        return 0
    print("usage: todo.py add [--high] <text> | list | export <file> | clear | count | last", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
