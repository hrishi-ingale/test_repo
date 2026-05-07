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
        # Validate priority: only accept 'low', 'medium', or 'high'
        valid_priorities = ['low', 'medium', 'high']
        if priority not in valid_priorities:
            raise ValueError(f"Invalid priority: {priority}. Must be one of {valid_priorities}")
        task = Task(title, priority)
        self.tasks.append(task)
        return task

    def remove_task(self, title):
        # Fixed: Keep tasks whose title does NOT match (was incorrectly filtering out non-matching tasks)
        self.tasks = [t for t in self.tasks if t.title != title]

    def get_tasks_by_priority(self, priority):
        # Filter and return tasks matching the specified priority
        return [t for t in self.tasks if t.priority == priority]

    def complete_task(self, title):
        # Find and mark the task as complete
        for task in self.tasks:
            if task.title == title:
                task.mark_complete()
                return
        # Raise error if task is not found
        raise ValueError(f"Task not found: {title}")

    def get_statistics(self):
        # Calculate and return task statistics
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.completed)
        pending = total - completed
        return {"total": total, "completed": completed, "pending": pending}

    def sort_tasks(self):
        # Fixed: Sort by priority order (high -> medium -> low) using numeric mapping
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        self.tasks.sort(key=lambda t: priority_order[t.priority])

    def export_tasks(self, filename):
        # Convert tasks to dictionaries with title, priority, and completed status
        tasks_data = [
            {
                "title": task.title,
                "priority": task.priority,
                "completed": task.completed
            }
            for task in self.tasks
        ]
        # Write tasks to JSON file with indentation for readability
        with open(filename, 'w') as f:
            json.dump(tasks_data, f, indent=2)
