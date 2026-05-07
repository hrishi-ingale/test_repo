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
        # Validate priority to only accept 'low', 'medium', or 'high'
        valid_priorities = ["low", "medium", "high"]
        if priority not in valid_priorities:
            raise ValueError(f"Invalid priority '{priority}'. Must be one of: {', '.join(valid_priorities)}")
        task = Task(title, priority)
        self.tasks.append(task)
        return task

    def remove_task(self, title):
        # Fix inverted filter logic to remove tasks that match the title
        self.tasks = [t for t in self.tasks if t.title != title]

    def get_tasks_by_priority(self, priority):
        # Filter and return tasks matching the specified priority
        return [t for t in self.tasks if t.priority == priority]

    def complete_task(self, title):
        # Raise ValueError if task is not found
        for task in self.tasks:
            if task.title == title:
                task.mark_complete()
                return
        raise ValueError(f"Task '{title}' not found")

    def get_statistics(self):
        # Return dictionary with total, completed, and pending task counts
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.completed)
        pending = total - completed
        return {"total": total, "completed": completed, "pending": pending}

    def sort_tasks(self):
        # Sort tasks by priority: high > medium > low
        priority_order = {"high": 0, "medium": 1, "low": 2}
        self.tasks.sort(key=lambda t: priority_order[t.priority])

    def export_tasks(self, filename):
        # Export tasks to JSON file with title, priority, and completed fields
        tasks_data = [
            {
                "title": task.title,
                "priority": task.priority,
                "completed": task.completed
            }
            for task in self.tasks
        ]
        with open(filename, 'w') as f:
            json.dump(tasks_data, f, indent=2)
