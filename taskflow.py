#!/usr/bin/env python3
"""taskflow — a tiny command-line task manager.

Tasks live in a JSON file (default: ~/.taskflow.json).
Standard library only, Python 3.10+.
"""

import argparse
import json
import os
import sys
from datetime import date

STORE = os.environ.get("TASKFLOW_FILE", os.path.expanduser("~/.taskflow.json"))

PRIORITIES = ("low", "normal", "high")
COLORS = {"low": "\033[36m", "normal": "\033[0m", "high": "\033[31m"}
RESET = "\033[0m"
DIM = "\033[2m"


def load_tasks():
    if not os.path.exists(STORE):
        return []
    with open(STORE, encoding="utf-8") as fh:
        return json.load(fh)


def save_tasks(tasks):
    with open(STORE, "w", encoding="utf-8") as fh:
        json.dump(tasks, fh, indent=2)


def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1


def add_task(args):
    tasks = load_tasks()
    task = {
        "id": next_id(tasks),
        "title": args.title,
        "priority": args.priority,
        "due": args.due,
        "done": False,
        "created": date.today().isoformat(),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: {task['title']}")


def list_tasks(args):
    tasks = load_tasks()
    visible = tasks if args.all else [t for t in tasks if not t["done"]]
    if not visible:
        print("Nothing here. Enjoy the quiet.")
        return
    today = date.today().isoformat()
    order = {name: i for i, name in enumerate(reversed(PRIORITIES))}
    for task in sorted(visible, key=lambda t: (t["done"], order[t["priority"]], t["id"])):
        mark = "x" if task["done"] else " "
        color = COLORS[task["priority"]] if sys.stdout.isatty() else ""
        reset = RESET if sys.stdout.isatty() else ""
        due = ""
        if task.get("due"):
            overdue = task["due"] < today and not task["done"]
            due = f"  (due {task['due']}{' — OVERDUE' if overdue else ''})"
        line = f"[{mark}] #{task['id']}  {task['title']}{due}"
        print(f"{color}{line}{reset}" if not task["done"] else f"{DIM}{line}{RESET}")


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def complete_task(args):
    tasks = load_tasks()
    task = find_task(tasks, args.id)
    if task is None:
        print(f"No task with id {args.id}.")
        return 1
    task["done"] = True
    save_tasks(tasks)
    print(f"Done: #{task['id']} {task['title']}")
    return 0


def delete_task(args):
    tasks = load_tasks()
    task = find_task(tasks, args.id)
    if task is None:
        print(f"No task with id {args.id}.")
        return 1
    tasks.remove(task)
    save_tasks(tasks)
    print(f"Deleted: #{task['id']} {task['title']}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(prog="taskflow", description="A tiny CLI task manager.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("title")
    p_add.add_argument("--priority", choices=PRIORITIES, default="normal")
    p_add.add_argument("--due", metavar="YYYY-MM-DD", default=None)
    p_add.set_defaults(func=add_task)

    p_list = sub.add_parser("list", help="List tasks")
    p_list.add_argument("--all", action="store_true", help="Include completed tasks")
    p_list.set_defaults(func=list_tasks)

    p_done = sub.add_parser("done", help="Mark a task complete")
    p_done.add_argument("id", type=int)
    p_done.set_defaults(func=complete_task)

    p_delete = sub.add_parser("delete", help="Delete a task")
    p_delete.add_argument("id", type=int)
    p_delete.set_defaults(func=delete_task)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
