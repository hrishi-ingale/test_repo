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
        valid_priorities = ['low', 'medium', 'high']
        if priority not in valid_priorities:
            raise ValueError(f"Invalid priority '{priority}'. Must be one of: {', '.join(valid_priorities)}")
        task = Task(title, priority)
        self.tasks.append(task)
        return task

    def remove_task(self, title):
        # TODO: Fix bug — this keeps tasks that EQUAL the title string, but should
        #       keep tasks whose title does NOT equal it (filter is inverted).
        self.tasks = [t for t in self.tasks if t == title]

    def get_tasks_by_priority(self, priority):
        # TODO: Implement — return a list of tasks matching the given priority.
        pass

    def complete_task(self, title):
        # TODO: Raise ValueError if no task with the given title exists.
        for task in self.tasks:
            if task.title == title:
                task.mark_complete()
                return

    def get_statistics(self):
        # TODO: Implement — return {"total": N, "completed": N, "pending": N}.
        return {}

    def sort_tasks(self):
        # TODO: Fix bug — sorts alphabetically which gives wrong order.
        #       Correct order should be high > medium > low.
        self.tasks.sort(key=lambda t: t.priority)

    def export_tasks(self, filename):
        # TODO: Implement — write tasks to a JSON file. Each task should be a dict
        #       with "title", "priority", and "completed" keys.
        pass
