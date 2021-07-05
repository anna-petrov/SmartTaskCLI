"""Entry point for the SmartTaskCLI executable.

The goal is to keep the interface small and predictable:

- `task add` to create a new task
- `task list` to inspect the current queue
- `task done` to mark an item as completed

Implementation will be filled in step by step.
"""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="task",
        description="Lightweight personal task helper",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("add", help="Add a new task (not implemented yet)")
    subparsers.add_parser("list", help="List tasks (not implemented yet)")
    subparsers.add_parser("done", help="Mark a task as done (not implemented yet)")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    # The command implementations will be wired in future iterations.
    parser.print_help()
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
