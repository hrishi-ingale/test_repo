"""Tests for the task manager."""

import unittest
from task_manager import Task, TaskManager


class TestTask(unittest.TestCase):
    def test_create_task(self):
        task = Task("Buy groceries", "high")
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.priority, "high")
        self.assertFalse(task.completed)

    def test_mark_complete(self):
        task = Task("Read book")
        task.mark_complete()
        self.assertTrue(task.completed)


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_add_task(self):
        task = self.manager.add_task("Write code", "high")
        self.assertEqual(len(self.manager.tasks), 1)
        self.assertEqual(task.title, "Write code")

    def test_remove_task(self):
        self.manager.add_task("Delete me")
        self.manager.remove_task("Delete me")
        self.assertEqual(len(self.manager.tasks), 0)

    def test_complete_task(self):
        self.manager.add_task("Finish report")
        self.manager.complete_task("Finish report")
        self.assertTrue(self.manager.tasks[0].completed)

    def test_complete_nonexistent_task(self):
        # Should raise an error for nonexistent task
        with self.assertRaises(ValueError):
            self.manager.complete_task("Nonexistent")

    def test_get_tasks_by_priority(self):
        self.manager.add_task("Task A", "high")
        self.manager.add_task("Task B", "low")
        self.manager.add_task("Task C", "high")
        high_tasks = self.manager.get_tasks_by_priority("high")
        self.assertEqual(len(high_tasks), 2)

    def test_invalid_priority(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("Bad task", "ultra")

    def test_get_statistics(self):
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        self.manager.complete_task("Task 1")
        stats = self.manager.get_statistics()
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["completed"], 1)
        self.assertEqual(stats["pending"], 1)

    def test_sort_tasks(self):
        self.manager.add_task("Low task", "low")
        self.manager.add_task("High task", "high")
        self.manager.add_task("Medium task", "medium")
        self.manager.sort_tasks()
        priorities = [t.priority for t in self.manager.tasks]
        self.assertEqual(priorities, ["high", "medium", "low"])

    def test_export_tasks(self):
        self.manager.add_task("Export me", "high")
        self.manager.export_tasks("test_output.json")
        import json, os
        self.assertTrue(os.path.exists("test_output.json"))
        with open("test_output.json") as f:
            data = json.load(f)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["title"], "Export me")
        os.remove("test_output.json")


if __name__ == "__main__":
    unittest.main()
