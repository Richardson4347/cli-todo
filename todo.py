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


def complete(index):
    items = load()
    items[index]["done"] = True
    save(items)


def delete(index):
    items = load()
    items.pop(index)
    save(items)


def list_items():
    items = load()
    for i, item in enumerate(items):
        mark = "x" if item["done"] else " "
        print(f"[{mark}] {i}: {item['text']}")


def main():
    if len(sys.argv) < 2:
        list_items()
        return

    cmd = sys.argv[1]
    if cmd == "add":
        add(" ".join(sys.argv[2:]))
    elif cmd == "done":
        complete(int(sys.argv[2]))
    elif cmd == "rm":
        delete(int(sys.argv[2]))
    else:
        list_items()


if __name__ == "__main__":
    main()
