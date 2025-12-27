"""
[Task]: T007
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: Command handlers for each user story functionality
"""

from typing import Optional
from models import Task
from storage import InMemoryStorage
from ui import (
    get_task_title, get_task_description, display_task_creation_confirmation,
    display_error, display_tasks, get_task_id, display_task_details,
    get_updated_title, get_updated_description, display_task_update_confirmation,
    confirm_deletion, display_task_deletion_confirmation, display_task_not_found,
    display_empty_title_error, display_title_too_long_error, display_deletion_cancelled,
    display_task_status_change
)


class TaskCommands:
    """
    Command handlers for each user story functionality:
    - Add Task
    - View Tasks
    - Update Task
    - Delete Task
    - Mark Task Complete/Incomplete
    """

    def __init__(self, storage: InMemoryStorage):
        """
        Initialize the command handlers with a storage instance.

        Args:
            storage: The storage manager to use for operations
        """
        self.storage = storage

    def add_task(self) -> None:
        """
        Handle the Add Task command.
        - Prompts for task title (required) and description (optional)
        - Validates title length (1-200 chars)
        - Creates task with unique ID and timestamps
        - Shows confirmation with task details
        """
        try:
            title = get_task_title()
            if not title or not title.strip():
                display_empty_title_error()
                return

            if len(title) > 200:
                display_title_too_long_error()
                return

            description = get_task_description()
            if len(description) > 1000:
                display_error("Description must be under 1000 characters")
                return

            task = self.storage.create_task(title, description)
            display_task_creation_confirmation(task)
        except ValueError as e:
            display_error(str(e))
        except Exception as e:
            display_error(f"Failed to create task: {str(e)}")

    def view_tasks(self) -> None:
        """
        Handle the View Tasks command.
        - Retrieves all tasks from storage
        - Displays them in a formatted table
        - Shows visual indicators for status (✓/○)
        - Handles empty state
        """
        try:
            tasks = self.storage.get_all_tasks()
            display_tasks(tasks)
        except Exception as e:
            display_error(f"Failed to retrieve tasks: {str(e)}")

    def update_task(self) -> None:
        """
        Handle the Update Task command.
        - Prompts for task ID
        - Validates task exists
        - Shows current task details
        - Allows updating title and/or description
        - Shows confirmation of update
        """
        try:
            task_id = get_task_id()
            task = self.storage.get_task_by_id(task_id)

            if not task:
                display_task_not_found(task_id)
                return

            display_task_details(task)

            new_title = get_updated_title(task.title)
            new_description = get_updated_description(task.description)

            # If no changes were made, exit early
            if new_title == task.title and new_description == task.description:
                display_error("No changes made")
                return

            # Validate title if it was changed
            if new_title != task.title:
                if not new_title or not new_title.strip():
                    display_empty_title_error()
                    return
                if len(new_title) > 200:
                    display_title_too_long_error()
                    return

            if len(new_description) > 1000:
                display_error("Description must be under 1000 characters")
                return

            success = self.storage.update_task(task_id, new_title, new_description)
            if success:
                updated_task = self.storage.get_task_by_id(task_id)
                if updated_task:
                    display_task_update_confirmation(updated_task)
            else:
                display_error(f"Failed to update task with ID {task_id}")
        except ValueError as e:
            display_error(f"Invalid input: {str(e)}")
        except Exception as e:
            display_error(f"Failed to update task: {str(e)}")

    def delete_task(self) -> None:
        """
        Handle the Delete Task command.
        - Prompts for task ID
        - Validates task exists
        - Shows task details for confirmation
        - Asks for confirmation before deletion
        - Removes task if confirmed
        - Shows confirmation of deletion
        """
        try:
            task_id = get_task_id()
            task = self.storage.get_task_by_id(task_id)

            if not task:
                display_task_not_found(task_id)
                return

            if confirm_deletion(task):
                success = self.storage.delete_task(task_id)
                if success:
                    display_task_deletion_confirmation(task_id)
                else:
                    display_error(f"Failed to delete task with ID {task_id}")
            else:
                display_deletion_cancelled()
        except ValueError as e:
            display_error(f"Invalid input: {str(e)}")
        except Exception as e:
            display_error(f"Failed to delete task: {str(e)}")

    def mark_task(self) -> None:
        """
        Handle the Mark Task command.
        - Prompts for task ID
        - Validates task exists
        - Toggles task status (pending ↔ complete)
        - Updates appropriate timestamps
        - Shows confirmation of status change
        """
        try:
            task_id = get_task_id()
            task = self.storage.get_task_by_id(task_id)

            if not task:
                display_task_not_found(task_id)
                return

            print(f"Current status: {task.status}")

            success = self.storage.toggle_task_status(task_id)
            if success:
                updated_task = self.storage.get_task_by_id(task_id)
                if updated_task:
                    display_task_status_change(updated_task)
            else:
                display_error(f"Failed to update task status for ID {task_id}")
        except ValueError as e:
            display_error(f"Invalid input: {str(e)}")
        except Exception as e:
            display_error(f"Failed to mark task: {str(e)}")