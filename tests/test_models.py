"""
[Task]: T-XXX
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: Tests for Task model
"""

import pytest
from datetime import datetime
from src.models import Task


def test_task_creation():
    """Test creating a task with valid data."""
    task = Task(
        id=1,
        title="Test task",
        description="Test description",
        status="pending"
    )
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.status == "pending"
    assert task.created_at is not None
    assert task.updated_at is not None
    assert task.completed_at is None


def test_task_validation():
    """Test task validation."""
    # Test valid title
    task = Task(id=1, title="Valid title")
    assert task.title == "Valid title"

    # Test title validation
    with pytest.raises(ValueError):
        Task(id=1, title="")

    with pytest.raises(ValueError):
        Task(id=1, title="   ")

    with pytest.raises(ValueError):
        Task(id=1, title="a" * 201)  # Too long


def test_task_status_validation():
    """Test task status validation."""
    # Valid statuses
    task1 = Task(id=1, title="Test", status="pending")
    assert task1.status == "pending"

    task2 = Task(id=2, title="Test", status="complete")
    assert task2.status == "complete"

    # Invalid status
    with pytest.raises(ValueError):
        Task(id=3, title="Test", status="invalid")


def test_mark_complete():
    """Test marking a task as complete."""
    task = Task(id=1, title="Test task")
    assert task.status == "pending"

    task.mark_complete()
    assert task.status == "complete"
    assert task.completed_at is not None


def test_mark_incomplete():
    """Test marking a task as incomplete."""
    task = Task(id=1, title="Test task")
    task.mark_complete()
    assert task.status == "complete"

    task.mark_incomplete()
    assert task.status == "pending"
    assert task.completed_at is None


def test_update_task():
    """Test updating a task."""
    task = Task(id=1, title="Original title", description="Original description")

    task.update(title="New title", description="New description")
    assert task.title == "New title"
    assert task.description == "New description"


def test_to_dict():
    """Test converting task to dictionary."""
    task = Task(id=1, title="Test task", description="Test description")
    task_dict = task.to_dict()

    assert task_dict["id"] == 1
    assert task_dict["title"] == "Test task"
    assert task_dict["description"] == "Test description"
    assert task_dict["status"] == "pending"