"""A simple task manager module."""

import json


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
        # Validate priority to ensure only 'low', 'medium', or 'high' are accepted
        if priority not in ["low", "medium", "high"]:
            raise ValueError(f"Invalid priority: {priority}. Must be 'low', 'medium', or 'high'.")
        task = Task(title, priority)
        self.tasks.append(task)
        return task

    def remove_task(self, title):
        # Filter out tasks that match the given title (fixed inverted logic)
        self.tasks = [t for t in self.tasks if t.title != title]

    def get_tasks_by_priority(self, priority):
        # Return all tasks that match the specified priority
        return [task for task in self.tasks if task.priority == priority]

    def complete_task(self, title):
        # Find and mark the task as complete, or raise error if not found
        for task in self.tasks:
            if task.title == title:
                task.mark_complete()
                return
        raise ValueError(f"Task not found: {title}")

    def get_statistics(self):
        # Calculate and return statistics: total, completed, and pending task counts
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task.completed)
        pending = total - completed
        return {"total": total, "completed": completed, "pending": pending}

    def sort_tasks(self):
        # Sort tasks by priority in correct order: high > medium > low
        priority_order = {"high": 0, "medium": 1, "low": 2}
        self.tasks.sort(key=lambda t: priority_order[t.priority])

    def export_tasks(self, filename):
        # Export all tasks to a JSON file with title, priority, and completed status
        tasks_data = [
            {
                "title": task.title,
                "priority": task.priority,
                "completed": task.completed
            }
            for task in self.tasks
        ]
        with open(filename, "w") as f:
            json.dump(tasks_data, f, indent=2)
