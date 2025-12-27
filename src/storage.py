"""
[Task]: T005
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: In-memory storage manager with create, read, update, delete, toggle operations
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
from models import Task


class InMemoryStorage:
    """
    In-memory storage manager for tasks using Python list/dictionary.
    Storage Operations:
    - Create: Add new task to list, assign next available ID, increment next_id
    - Read: Filter tasks by ID or return all tasks
    - Update: Find task by ID, update fields, update updated_at timestamp
    - Delete: Remove task from list by ID
    - Toggle Status: Find task by ID, update status and timestamps accordingly
    """

    def __init__(self):
        """
        Initialize the in-memory storage with an empty task list and starting ID counter.
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def create_task(self, title: str, description: str = "") -> Task:
        """
        Create a new task with the given title and optional description.
        Assigns the next available ID and manages timestamps.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            Task: The created Task object
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            status="pending",
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task: The task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List[Task]: List of all tasks
        """
        return self._tasks.copy()  # Return a copy to prevent external modification

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            bool: True if the task was updated, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.update(title, description)
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle a task's status between "pending" and "complete".

        Args:
            task_id: The ID of the task to toggle

        Returns:
            bool: True if the task status was toggled, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            if task.status == "pending":
                task.mark_complete()
            else:
                task.mark_incomplete()
            return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            int: The next available ID
        """
        return self._next_id

    def get_task_count(self) -> int:
        """
        Get the total number of tasks.

        Returns:
            int: The number of tasks
        """
        return len(self._tasks)

    def clear_all_tasks(self) -> None:
        """
        Clear all tasks from storage (useful for testing).
        """
        self._tasks.clear()
        self._next_id = 1