"""
[Task]: T006
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: User interface functions for input/output, menu display, error handling
"""

from typing import List, Optional, Tuple
from datetime import datetime
from models import Task


def display_menu() -> None:
    """
    Display the main menu with all available options.
    """
    print("\n" + "="*50)
    print("           TODO APP - MAIN MENU")
    print("="*50)
    print("  1. Add Task")
    print("  2. View All Tasks")
    print("  3. Update Task")
    print("  4. Delete Task")
    print("  5. Mark Task Complete/Incomplete")
    print("  6. Exit")
    print("="*50)


def get_user_choice() -> str:
    """
    Get user choice from the main menu.

    Returns:
        str: The user's choice
    """
    return input("\nEnter your choice (1-6): ").strip()


def display_error(message: str) -> None:
    """
    Display an error message.

    Args:
        message: The error message to display
    """
    print(f"❌ Error: {message}")


def display_success(message: str) -> None:
    """
    Display a success message.

    Args:
        message: The success message to display
    """
    print(f"✓ {message}")


def get_task_title() -> str:
    """
    Prompt user for task title.

    Returns:
        str: The task title entered by the user
    """
    return input("Enter task title: ").strip()


def get_task_description() -> str:
    """
    Prompt user for task description (optional).

    Returns:
        str: The task description entered by the user
    """
    description = input("Enter description (optional): ").strip()
    return description


def display_task_creation_confirmation(task: Task) -> None:
    """
    Display confirmation of task creation.

    Args:
        task: The created task
    """
    print("\n✓ Task created successfully!")
    print(f"  ID: {task.id}")
    print(f"  Title: {task.title}")
    print(f"  Status: {task.status}")
    if task.description:
        print(f"  Description: {task.description}")


def display_tasks(tasks: List[Task]) -> None:
    """
    Display all tasks in a formatted table.

    Args:
        tasks: List of tasks to display
    """
    if not tasks:
        print("\nNo tasks yet. Add one to get started!")
        return

    # Print table header
    print("\n" + "="*70)
    print(f"{'ID':<4} | {'Title':<30} | {'Status':<12} | {'Created':<15}")
    print("-"*70)

    # Print each task
    for task in tasks:
        status_symbol = "✓ Done" if task.status == "complete" else "○ Pending"
        created_str = task.created_at.strftime("%b %d, %I:%M%p") if task.created_at else "N/A"
        title = task.title[:27] + "..." if len(task.title) > 30 else task.title
        print(f"{task.id:<4} | {title:<30} | {status_symbol:<12} | {created_str:<15}")

    print("="*70)


def get_task_id() -> int:
    """
    Prompt user for a task ID.

    Returns:
        int: The task ID entered by the user
    """
    while True:
        try:
            task_id_str = input("Enter task ID: ").strip()
            task_id = int(task_id_str)
            if task_id <= 0:
                display_error("Task ID must be a positive number")
                continue
            return task_id
        except ValueError:
            display_error("Please enter a valid number")
            continue


def display_task_details(task: Task) -> None:
    """
    Display the details of a specific task.

    Args:
        task: The task to display details for
    """
    print(f"\nCurrent task:")
    print(f"  ID: {task.id}")
    print(f"  Title: {task.title}")
    print(f"  Description: {task.description}")
    print(f"  Status: {task.status}")


def get_updated_title(current_title: str) -> str:
    """
    Prompt user for an updated title, allowing to keep the current one.

    Args:
        current_title: The current title

    Returns:
        str: The updated title (or current if user presses Enter)
    """
    new_title = input(f"Enter new title (press Enter to keep '{current_title}'): ").strip()
    return new_title if new_title else current_title


def get_updated_description(current_description: str) -> str:
    """
    Prompt user for an updated description, allowing to keep the current one.

    Args:
        current_description: The current description

    Returns:
        str: The updated description (or current if user presses Enter)
    """
    new_desc = input(f"Enter new description (press Enter to keep '{current_description}'): ").strip()
    return new_desc if new_desc else current_description


def display_task_update_confirmation(task: Task) -> None:
    """
    Display confirmation of task update.

    Args:
        task: The updated task
    """
    print("\n✓ Task updated successfully!")
    print(f"  ID: {task.id}")
    print(f"  Title: {task.title}")
    print(f"  Status: {task.status}")


def confirm_deletion(task: Task) -> bool:
    """
    Ask user to confirm deletion of a task.

    Args:
        task: The task to be deleted

    Returns:
        bool: True if user confirms deletion, False otherwise
    """
    print(f"\nTask to delete:")
    print(f"  ID: {task.id}")
    print(f"  Title: {task.title}")
    print(f"  Status: {task.status}")

    while True:
        confirm = input("\nAre you sure you want to delete this task? (Y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            return True
        elif confirm in ['n', 'no']:
            return False
        else:
            display_error("Please enter Y or N")


def display_task_deletion_confirmation(task_id: int) -> None:
    """
    Display confirmation of task deletion.

    Args:
        task_id: The ID of the deleted task
    """
    print(f"\n✓ Task with ID {task_id} deleted successfully!")


def display_task_status_change(task: Task) -> None:
    """
    Display confirmation of task status change.

    Args:
        task: The task with updated status
    """
    status_text = "complete" if task.status == "complete" else "pending"
    print(f"\n✓ Task marked as {status_text}!")
    print(f"  ID: {task.id}")
    print(f"  Title: {task.title}")
    print(f"  Status: {'✓ Complete' if task.status == 'complete' else '○ Pending'}")
    if task.status == "complete" and task.completed_at:
        completed_str = task.completed_at.strftime("%b %d, %I:%M%p")
        print(f"  Completed: {completed_str}")


def display_goodbye() -> None:
    """
    Display goodbye message when exiting the application.
    """
    print("\n👋 Goodbye! Thanks for using the Todo App.")


def display_invalid_choice() -> None:
    """
    Display message for invalid menu choice.
    """
    display_error("Please enter a number between 1-6")


def display_invalid_input() -> None:
    """
    Display message for invalid input.
    """
    display_error("Please enter a valid number")


def display_task_not_found(task_id: int) -> None:
    """
    Display message when a task is not found.

    Args:
        task_id: The ID of the task that was not found
    """
    display_error(f"Task ID {task_id} not found")


def display_empty_title_error() -> None:
    """
    Display error for empty title.
    """
    display_error("Title cannot be empty")


def display_title_too_long_error() -> None:
    """
    Display error for title that is too long.
    """
    display_error("Title must be under 200 characters")


def display_deletion_cancelled() -> None:
    """
    Display message when deletion is cancelled.
    """
    print("\nDeletion cancelled.")


def display_keyboard_interrupt() -> None:
    """
    Display message when keyboard interrupt is caught.
    """
    print("\n\n👋 Goodbye! Thanks for using the Todo App.")