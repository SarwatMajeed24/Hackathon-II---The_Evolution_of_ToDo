"""
[Task]: T-XXX
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: Tests for in-memory storage
"""

import pytest
from src.storage import InMemoryStorage


def test_create_task():
    """Test creating a task."""
    storage = InMemoryStorage()
    task = storage.create_task("Test title", "Test description")

    assert task.id == 1
    assert task.title == "Test title"
    assert task.description == "Test description"
    assert task.status == "pending"


def test_get_task_by_id():
    """Test retrieving a task by ID."""
    storage = InMemoryStorage()
    created_task = storage.create_task("Test title")

    retrieved_task = storage.get_task_by_id(created_task.id)
    assert retrieved_task is not None
    assert retrieved_task.id == created_task.id
    assert retrieved_task.title == created_task.title

    # Test non-existent task
    assert storage.get_task_by_id(999) is None


def test_get_all_tasks():
    """Test retrieving all tasks."""
    storage = InMemoryStorage()
    task1 = storage.create_task("Task 1")
    task2 = storage.create_task("Task 2")

    all_tasks = storage.get_all_tasks()
    assert len(all_tasks) == 2
    assert task1 in all_tasks
    assert task2 in all_tasks


def test_update_task():
    """Test updating a task."""
    storage = InMemoryStorage()
    task = storage.create_task("Original title", "Original description")

    success = storage.update_task(task.id, "New title", "New description")
    assert success is True

    updated_task = storage.get_task_by_id(task.id)
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"


def test_delete_task():
    """Test deleting a task."""
    storage = InMemoryStorage()
    task = storage.create_task("Test title")

    # Verify task exists
    assert storage.get_task_by_id(task.id) is not None

    # Delete task
    success = storage.delete_task(task.id)
    assert success is True

    # Verify task no longer exists
    assert storage.get_task_by_id(task.id) is None


def test_toggle_task_status():
    """Test toggling task status."""
    storage = InMemoryStorage()
    task = storage.create_task("Test title")

    # Initially pending
    assert task.status == "pending"

    # Toggle to complete
    success = storage.toggle_task_status(task.id)
    assert success is True

    updated_task = storage.get_task_by_id(task.id)
    assert updated_task.status == "complete"

    # Toggle back to pending
    storage.toggle_task_status(task.id)
    updated_task = storage.get_task_by_id(task.id)
    assert updated_task.status == "pending"


def test_task_count():
    """Test getting task count."""
    storage = InMemoryStorage()
    assert storage.get_task_count() == 0

    storage.create_task("Task 1")
    assert storage.get_task_count() == 1

    storage.create_task("Task 2")
    assert storage.get_task_count() == 2


def test_clear_all_tasks():
    """Test clearing all tasks."""
    storage = InMemoryStorage()
    storage.create_task("Task 1")
    storage.create_task("Task 2")

    assert storage.get_task_count() == 2

    storage.clear_all_tasks()

    assert storage.get_task_count() == 0
    assert storage.get_next_id() == 1  # Should reset counter