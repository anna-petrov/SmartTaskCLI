from pathlib import Path

from smarttaskcli.storage import TaskStore


def test_add_and_list(tmp_path: Path) -> None:
    db_path = tmp_path / "tasks.json"
    store = TaskStore(db_path)

    created = store.add("try out the cli", tags=["cli"], priority="normal")

    assert created.id == 1
    tasks = store.list()
    assert len(tasks) == 1
    assert tasks[0].title == "try out the cli"
    assert tasks[0].tags == ["cli"]


def test_mark_done(tmp_path: Path) -> None:
    db_path = tmp_path / "tasks.json"
    store = TaskStore(db_path)

    task = store.add("write a tiny test")
    assert not task.done

    changed = store.mark_done(task.id)
    assert changed

    tasks = store.list(include_done=True)
    assert tasks[0].done is True
