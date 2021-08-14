"""Local JSON-backed storage for tasks.

Tasks are stored in a simple list of dictionaries with the
following fields:

- id: monotonically increasing integer
- title: short description provided by the user
- tags: list of strings
- priority: optional string, such as "low", "normal", "high"
- done: boolean flag

The storage format is intentionally simple so that the data can be
inspected and edited by hand if needed.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable, List, Optional


DEFAULT_DB_NAME = "tasks.json"


@dataclass
class Task:
    id: int
    title: str
    tags: List[str]
    priority: Optional[str]
    done: bool = False


class TaskStore:
    def __init__(self, path: Path | None = None) -> None:
        self.path = path or Path(DEFAULT_DB_NAME)

    def _load_raw(self) -> list[dict]:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                return []
        if not isinstance(data, list):
            return []
        return [d for d in data if isinstance(d, dict)]

    def _dump_raw(self, items: Iterable[dict]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf8") as f:
            json.dump(list(items), f, indent=2, sort_keys=True)

    def load(self) -> list[Task]:
        raw = self._load_raw()
        tasks: list[Task] = []
        for item in raw:
            try:
                task = Task(
                    id=int(item.get("id", 0)),
                    title=str(item.get("title", "")),
                    tags=list(item.get("tags", [])),
                    priority=item.get("priority"),
                    done=bool(item.get("done", False)),
                )
            except Exception:
                continue
            tasks.append(task)
        return tasks

    def _next_id(self, tasks: list[Task]) -> int:
        if not tasks:
            return 1
        return max(t.id for t in tasks) + 1

    def add(self, title: str, tags: list[str] | None = None, priority: str | None = None) -> Task:
        tasks = self.load()
        task = Task(
            id=self._next_id(tasks),
            title=title,
            tags=tags or [],
            priority=priority,
            done=False,
        )
        tasks.append(task)
        self._dump_raw(asdict(t) for t in tasks)
        return task

    def mark_done(self, task_id: int) -> bool:
        tasks = self.load()
        updated = False
        for task in tasks:
            if task.id == task_id:
                task.done = True
                updated = True
                break
        if updated:
            self._dump_raw(asdict(t) for t in tasks)
        return updated

    def list(self, include_done: bool = False) -> list[Task]:
        tasks = self.load()
        if include_done:
            return tasks
        return [t for t in tasks if not t.done]
