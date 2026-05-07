"""A simple task manager module."""


class Task:
    def __init__(self, title, priority="medium"):
        self.title = title
        self.priority = priority
        self.completed = False

    def mark_complete(self):
        self.completed = True

    def __repr__(self):
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.title} (priority: {self.priority})"


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, priority="medium"):
        valid_priorities = ["high", "medium", "low"]
        if priority not in valid_priorities:
            raise ValueError(f"Invalid priority: {priority}. Must be one of {valid_priorities}")
        task = Task(title, priority)
        self.tasks.append(task)
        return task

    def remove_task(self, title):
        self.tasks = [t for t in self.tasks if t.title != title]

    def get_tasks_by_priority(self, priority):
        return [task for task in self.tasks if task.priority == priority]

    def complete_task(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_complete()
                return
        raise ValueError(f"Task not found: {title}")

    def get_statistics(self):
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task.completed)
        pending = total - completed
        return {"total": total, "completed": completed, "pending": pending}

    def sort_tasks(self):
        # TODO: Fix bug — sorts alphabetically which gives wrong order.
        #       Correct order should be high > medium > low.
        self.tasks.sort(key=lambda t: t.priority)

    def export_tasks(self, filename):
        # TODO: Implement — write tasks to a JSON file. Each task should be a dict
        #       with "title", "priority", and "completed" keys.
        pass
