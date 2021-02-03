import sys
import json

TODO_FILE = "todos.json"


def load():
    try:
        with open(TODO_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save(items):
    with open(TODO_FILE, "w") as f:
        json.dump(items, f, indent=2)


def add(text):
    items = load()
    items.append({"text": text, "done": False})
    save(items)


def list_items():
    items = load()
    for i, item in enumerate(items):
        mark = "x" if item["done"] else " "
        print(f"[{mark}] {i}: {item['text']}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        list_items()
    elif sys.argv[1] == "add":
        add(" ".join(sys.argv[2:]))
    else:
        list_items()
