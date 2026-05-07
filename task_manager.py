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
        # Validate priority to ensure only valid values are accepted (fixes TODO #1)
        if priority not in ["high", "medium", "low"]:
            raise ValueError(f"Invalid priority: {priority}. Must be 'high', 'medium', or 'low'.")
        task = Task(title, priority)
        self.tasks.append(task)
        return task

    def remove_task(self, title):
        # Fixed inverted logic - now keeps tasks where title does NOT match (fixes TODO #2)
        self.tasks = [t for t in self.tasks if t.title != title]

    def get_tasks_by_priority(self, priority):
        # Filter and return tasks matching the given priority (implements TODO #3)
        return [t for t in self.tasks if t.priority == priority]

    def complete_task(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_complete()
                return
        # Raise error when task is not found (fixes TODO #4)
        raise ValueError(f"Task not found: {title}")

    def get_statistics(self):
        # Calculate and return task statistics (implements TODO #5)
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.completed)
        pending = total - completed
        return {"total": total, "completed": completed, "pending": pending}

    def sort_tasks(self):
        # Use custom priority order to sort high > medium > low (fixes TODO #6)
        priority_order = {"high": 0, "medium": 1, "low": 2}
        self.tasks.sort(key=lambda t: priority_order[t.priority])

    def export_tasks(self, filename):
        # Convert tasks to dictionary format for JSON serialization (implements TODO #7)
        tasks_data = [
            {
                "title": task.title,
                "priority": task.priority,
                "completed": task.completed
            }
            for task in self.tasks
        ]
        # Write tasks to JSON file with readable formatting
        with open(filename, 'w') as f:
            json.dump(tasks_data, f, indent=2)
