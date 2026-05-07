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
        # Validate that priority is one of the allowed values
        valid_priorities = ["high", "medium", "low"]
        if priority not in valid_priorities:
            raise ValueError(f"Invalid priority: {priority}. Must be one of {valid_priorities}")
        task = Task(title, priority)
        self.tasks.append(task)
        return task

    def remove_task(self, title):
        # Filter out tasks that match the given title (keep tasks that DON'T match)
        self.tasks = [t for t in self.tasks if t.title != title]

    def get_tasks_by_priority(self, priority):
        # Return a list of tasks that match the specified priority
        return [task for task in self.tasks if task.priority == priority]

    def complete_task(self, title):
        # Find the task by title and mark it as complete
        for task in self.tasks:
            if task.title == title:
                task.mark_complete()
                return
        # If no task was found, raise an error
        raise ValueError(f"Task not found: {title}")

    def get_statistics(self):
        # Calculate total, completed, and pending task counts
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task.completed)
        pending = total - completed
        return {"total": total, "completed": completed, "pending": pending}

    def sort_tasks(self):
        # Sort tasks by priority using a custom order (high > medium > low)
        priority_order = {"high": 0, "medium": 1, "low": 2}
        self.tasks.sort(key=lambda t: priority_order[t.priority])

    def export_tasks(self, filename):
        # Convert tasks to a list of dictionaries for JSON serialization
        tasks_data = [
            {
                "title": task.title,
                "priority": task.priority,
                "completed": task.completed
            }
            for task in self.tasks
        ]
        # Write the tasks data to a JSON file
        with open(filename, 'w') as f:
            json.dump(tasks_data, f, indent=2)
