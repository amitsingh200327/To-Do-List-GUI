"""
storage.py
----------
Handles saving and loading tasks to/from a JSON file on disk.
Tasks persist between sessions — closing and reopening the app
will show all previously added tasks.

File format (tasks.json):
    [
        {
            "id": 1,
            "title": "Buy groceries",
            "created_at": "2026-06-19 12:00:00"
        },
        ...
    ]
"""

import json
import os
from datetime import datetime

# tasks.json lives one level above src/, in the project root
TASKS_PATH = os.path.join(os.path.dirname(__file__), "..", "tasks.json")


def load_tasks() -> list:
    """
    Load all tasks from the JSON file.

    Returns:
        A list of task dicts. Returns an empty list if the file does
        not exist yet (first run) or is corrupted.
    """
    if not os.path.isfile(TASKS_PATH):
        return []
    try:
        with open(TASKS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list) -> None:
    """
    Write the full task list to the JSON file.

    Args:
        tasks: The current list of task dicts to persist.
    """
    with open(TASKS_PATH, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def add_task(tasks: list, title: str) -> list:
    """
    Add a new task to the list and save to disk.

    Args:
        tasks: The current in-memory task list.
        title: The task title entered by the user.

    Returns:
        The updated task list with the new entry appended.
    """
    new_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({
        "id": new_id,
        "title": title.strip(),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    save_tasks(tasks)
    return tasks


def delete_task(tasks: list, task_id: int) -> list:
    """
    Remove a task by its ID and save to disk.

    Args:
        tasks:   The current in-memory task list.
        task_id: The integer ID of the task to remove.

    Returns:
        The updated task list with the entry removed.
    """
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)
    return tasks
