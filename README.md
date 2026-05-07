# Task Manager

A simple Python task manager with known TODOs for demonstrating automated fixes.

## Files

- `task_manager.py` — Main module with 7 TODO items to resolve
- `test_task_manager.py` — Test suite (6 of 11 tests fail until TODOs are fixed)

## Requirements

- Python 3.10+

No external dependencies needed.

## Running Tests

```bash
python3 -m unittest test_task_manager -v
```

## Using the Module

```python
from task_manager import TaskManager

manager = TaskManager()
manager.add_task("Buy groceries", "high")
manager.add_task("Read a book", "low")
manager.sort_tasks()
print(manager.tasks)
```

## Known TODOs

Run this to see all TODOs in the code:

```bash
grep -n "# TODO:" task_manager.py
```

| # | Method | Issue |
|---|--------|-------|
| 1 | `add_task` | Validate priority — reject invalid values |
| 2 | `remove_task` | Fix inverted filter (keeps wrong tasks) |
| 3 | `get_tasks_by_priority` | Implement filtering |
| 4 | `complete_task` | Raise error when task not found |
| 5 | `get_statistics` | Return total/completed/pending counts |
| 6 | `sort_tasks` | Fix ordering (high > medium > low) |
| 7 | `export_tasks` | Write tasks to JSON file |
