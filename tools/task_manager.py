import json
from pathlib import Path
from assistant.models import TaskItem

TASK_FILE = Path("data/tasks.json")


def load_tasks():
    if not TASK_FILE.exists():
        return []

    try:
        with open(TASK_FILE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Warning: Tasks file contains invalid JSON.")
        return []

    except OSError as error:
        print(f"File error: {error}")
        return []def load_tasks():
    if not TASK_FILE.exists():
        return []

    try:
        with open(TASK_FILE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Warning: Tasks file contains invalid JSON.")
        return []

    except OSError as error:
        print(f"File error: {error}")
        return []


def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(title: str):
    tasks = load_tasks()

    if tasks:
        new_id = max(task["id"] for task in tasks) + 1
    else:
        new_id = 1

    new_task = TaskItem(
        id=new_id,
        title=title
    )

    tasks.append(new_task.model_dump())

    save_tasks(tasks)

    return new_task


def list_tasks():
    tasks = load_tasks()

    return tasks

def complete_task(task_id: int):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            return task

    return None

def delete_task(task_id: int):
    tasks = load_tasks()

    updated_tasks = [
        task for task in tasks
        if task["id"] != task_id
    ]

    if len(tasks) == len(updated_tasks):
        return False

    save_tasks(updated_tasks)

    return True