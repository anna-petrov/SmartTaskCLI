"""Entry point for the SmartTaskCLI executable.

The goal is to keep the interface small and predictable:

- `task add` to create a new task
- `task list` to inspect the current queue
- `task done` to mark an item as completed

Implementation will be filled in step by step.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from .storage import TaskStore


def handle_add(args) -> int:
    store = TaskStore(Path(getattr(args, "db_path", "tasks.json")))
    tags = args.tags or []
    task = store.add(args.title, tags=tags, priority=args.priority)
    print(f"[{task.id}] {task.title}")
    return 0


def handle_list(args) -> int:
    store = TaskStore(Path(getattr(args, "db_path", "tasks.json")))
    tasks = store.list(include_done=args.all)
    for task in tasks:
        flag = "x" if task.done else " "
        tag_str = f" ({', '.join(task.tags)})" if task.tags else ""
        priority = f" !{task.priority}" if task.priority else ""
        print(f"[{task.id}] [{flag}]{priority} {task.title}{tag_str}")
    return 0


def handle_done(args) -> int:
    store = TaskStore(Path(getattr(args, "db_path", "tasks.json")))
    ok = store.mark_done(args.id)
    if not ok:
        print(f"No task with id {args.id}")
        return 1
    return 0



def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="task",
        description="Lightweight personal task helper",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Short description of the task")
    add_parser.add_argument("--tag", dest="tags", action="append", help="Tag to attach to the task")
    add_parser.add_argument("--priority", choices=["low", "normal", "high"], help="Optional priority label")

    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("--all", action="store_true", help="Show completed tasks as well")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("id", type=int, help="Identifier of the task to complete")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        return handle_add(args)
    if args.command == "list":
        return handle_list(args)
    if args.command == "done":
        return handle_done(args)

    parser.print_help()
    return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
