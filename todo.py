import argparse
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


def add(text, priority="normal"):
    items = load()
    items.append({"text": text, "done": False, "priority": priority})
    save(items)


def edit(index, text):
    items = load()
    if not 0 <= index < len(items):
        print(f"No todo at index {index}")
        return
    items[index]["text"] = text
    save(items)


def complete(index):
    items = load()
    if not 0 <= index < len(items):
        print(f"No todo at index {index}")
        return
    items[index]["done"] = True
    save(items)


def delete(index):
    items = load()
    if not 0 <= index < len(items):
        print(f"No todo at index {index}")
        return
    items.pop(index)
    save(items)


def list_items():
    items = load()
    if not items:
        print("No todos yet.")
        return
    order = {"high": 0, "normal": 1, "low": 2}
    for i, item in sorted(enumerate(items), key=lambda p: order.get(p[1].get("priority", "normal"), 1)):
        mark = "x" if item["done"] else " "
        prio = item.get("priority", "normal")
        print(f"[{mark}] {i}: ({prio}) {item['text']}")


def build_parser():
    parser = argparse.ArgumentParser(description="A tiny todo list CLI")
    sub = parser.add_subparsers(dest="command")

    add_p = sub.add_parser("add", help="add a todo")
    add_p.add_argument("text", nargs="+")
    add_p.add_argument("--priority", choices=["high", "normal", "low"], default="normal")

    edit_p = sub.add_parser("edit", help="edit a todo's text")
    edit_p.add_argument("index", type=int)
    edit_p.add_argument("text", nargs="+")

    done_p = sub.add_parser("done", help="mark a todo as done")
    done_p.add_argument("index", type=int)

    rm_p = sub.add_parser("rm", help="remove a todo")
    rm_p.add_argument("index", type=int)

    sub.add_parser("list", help="list todos")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        add(" ".join(args.text), priority=args.priority)
    elif args.command == "edit":
        edit(args.index, " ".join(args.text))
    elif args.command == "done":
        complete(args.index)
    elif args.command == "rm":
        delete(args.index)
    else:
        list_items()


if __name__ == "__main__":
    main()
