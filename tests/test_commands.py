"""
[Task]: T-XXX
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: Tests for command handlers
"""

import pytest
from unittest.mock import patch, MagicMock
from src.commands import TaskCommands
from src.storage import InMemoryStorage


def test_add_task():
    """Test adding a task."""
    storage = InMemoryStorage()
    commands = TaskCommands(storage)

    # Test that storage is initially empty
    assert storage.get_task_count() == 0

    # Add a task directly to storage to test
    task = storage.create_task("Test title", "Test description")

    # Verify task was added
    assert storage.get_task_count() == 1
    assert task.title == "Test title"
    assert task.description == "Test description"
    assert task.status == "pending"


def test_view_tasks():
    """Test viewing tasks."""
    storage = InMemoryStorage()
    commands = TaskCommands(storage)

    # Add some tasks
    task1 = storage.create_task("Task 1", "Description 1")
    task2 = storage.create_task("Task 2", "Description 2")

    # Get all tasks
    all_tasks = storage.get_all_tasks()
    assert len(all_tasks) == 2
    assert task1 in all_tasks
    assert task2 in all_tasks


def test_update_task():
    """Test updating a task."""
    storage = InMemoryStorage()
    task = storage.create_task("Original title", "Original description")

    # Update the task directly in storage
    success = storage.update_task(task.id, "New title", "New description")
    assert success is True

    # Verify the update
    updated_task = storage.get_task_by_id(task.id)
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"


def test_delete_task():
    """Test deleting a task."""
    storage = InMemoryStorage()
    task = storage.create_task("Test title", "Test description")

    # Verify task exists
    assert storage.get_task_by_id(task.id) is not None

    # Delete task
    success = storage.delete_task(task.id)
    assert success is True

    # Verify task no longer exists
    assert storage.get_task_by_id(task.id) is None


def test_mark_task():
    """Test marking a task complete/incomplete."""
    storage = InMemoryStorage()
    task = storage.create_task("Test title")

    # Initially pending
    assert task.status == "pending"

    # Mark as complete
    success = storage.toggle_task_status(task.id)
    assert success is True

    updated_task = storage.get_task_by_id(task.id)
    assert updated_task.status == "complete"

    # Mark as incomplete
    storage.toggle_task_status(task.id)
    updated_task = storage.get_task_by_id(task.id)
    assert updated_task.status == "pending"