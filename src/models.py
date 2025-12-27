"""
[Task]: T004
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: Task data model with validation for title, description, status, timestamps
"""

from datetime import datetime
from typing import Optional, Dict, Any
import re


class Task:
    """
    Represents a todo item with attributes: id (int, unique), title (str, required 1-200 chars),
    description (str, optional 0-1000 chars), status (str, "pending" or "complete"),
    created_at (datetime), updated_at (datetime), completed_at (datetime, optional)
    """

    def __init__(
        self,
        id: int,
        title: str,
        description: str = "",
        status: str = "pending",
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        completed_at: Optional[datetime] = None
    ):
        """
        Initialize a Task instance with validation.

        Args:
            id: Unique identifier for the task
            title: Task title/description (required, 1-200 chars)
            description: Optional detailed description (0-1000 chars)
            status: Current task status ("pending" or "complete")
            created_at: Timestamp when task was created
            updated_at: Timestamp when task was last updated
            completed_at: Timestamp when task was marked complete (optional)
        """
        self.id = id
        self.title = self._validate_title(title)
        self.description = self._validate_description(description)
        self.status = self._validate_status(status)
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
        self.completed_at = completed_at

    def _validate_title(self, title: str) -> str:
        """
        Validate title according to requirements: 1-200 characters, cannot be empty or whitespace only.

        Args:
            title: The title to validate

        Returns:
            str: The validated title

        Raises:
            ValueError: If title doesn't meet requirements
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        if len(title) < 1 or len(title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")

        return title.strip()

    def _validate_description(self, description: str) -> str:
        """
        Validate description according to requirements: 0-1000 characters.

        Args:
            description: The description to validate

        Returns:
            str: The validated description

        Raises:
            ValueError: If description doesn't meet requirements
        """
        if description and len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        return description

    @staticmethod
    def validate_title_length(title: str) -> bool:
        """
        Static method to validate title length (1-200 characters).

        Args:
            title: The title to validate

        Returns:
            bool: True if title length is valid, False otherwise
        """
        return 1 <= len(title) <= 200

    @staticmethod
    def validate_description_length(description: str) -> bool:
        """
        Static method to validate description length (0-1000 characters).

        Args:
            description: The description to validate

        Returns:
            bool: True if description length is valid, False otherwise
        """
        return 0 <= len(description) <= 1000

    def _validate_status(self, status: str) -> str:
        """
        Validate status according to requirements: must be "pending" or "complete".

        Args:
            status: The status to validate

        Returns:
            str: The validated status

        Raises:
            ValueError: If status is not "pending" or "complete"
        """
        if status not in ["pending", "complete"]:
            raise ValueError('Status must be either "pending" or "complete"')

        return status

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the Task object to a dictionary representation.

        Returns:
            Dict[str, Any]: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None
        }

    def mark_complete(self) -> None:
        """
        Mark the task as complete and update timestamps.
        """
        self.status = "complete"
        self.completed_at = datetime.now()
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """
        Mark the task as incomplete and update timestamps.
        """
        self.status = "pending"
        self.completed_at = None
        self.updated_at = datetime.now()

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """
        Update the task with new title and/or description.

        Args:
            title: New title (optional)
            description: New description (optional)
        """
        if title is not None:
            self.title = self._validate_title(title)
        if description is not None:
            self.description = self._validate_description(description)

        self.updated_at = datetime.now()

    def __repr__(self) -> str:
        """
        String representation of the Task object.

        Returns:
            str: String representation
        """
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"

    def __str__(self) -> str:
        """
        Human-readable string representation of the Task object.

        Returns:
            str: Human-readable string
        """
        status_symbol = "✓" if self.status == "complete" else "○"
        return f"[{status_symbol}] {self.title} (ID: {self.id})"