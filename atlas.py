# Atlas practice baseline: the default currently includes all tasks.
TASKS = [
    {"title": "Read brief", "done": True},
    {"title": "Write plan", "done": False},
    {"title": "Ask reviewer", "done": False},
]


def select_tasks(tasks, mode="all"):
    if mode == "all":
        return list(tasks)
    if mode == "incomplete":
        return [task for task in tasks if not task["done"]]
    raise ValueError("Unknown mode")


def titles(tasks):
    return [task["title"] for task in tasks]
