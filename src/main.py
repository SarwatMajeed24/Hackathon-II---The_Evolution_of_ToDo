"""
[Task]: T008
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: Main application loop with menu navigation
"""

import sys
from typing import NoReturn
from storage import InMemoryStorage
from commands import TaskCommands
from ui import (
    display_menu, get_user_choice, display_invalid_choice, display_invalid_input,
    display_goodbye, display_keyboard_interrupt
)


class TodoApp:
    """
    Main application class that handles the menu navigation and command execution.
    """

    def __init__(self):
        """
        Initialize the application with storage and command handlers.
        """
        self.storage = InMemoryStorage()
        self.commands = TaskCommands(self.storage)

    def run(self) -> NoReturn:
        """
        Main application loop with menu navigation.
        Handles user input, command execution, and navigation between features.
        """
        try:
            while True:
                display_menu()
                choice = get_user_choice()

                if choice == "1":
                    self.commands.add_task()
                elif choice == "2":
                    self.commands.view_tasks()
                elif choice == "3":
                    self.commands.update_task()
                elif choice == "4":
                    self.commands.delete_task()
                elif choice == "5":
                    self.commands.mark_task()
                elif choice == "6":
                    display_goodbye()
                    sys.exit(0)
                else:
                    try:
                        # Try to convert to int to see if it's a number outside range
                        num_choice = int(choice)
                        display_invalid_choice()
                    except ValueError:
                        # Not a number at all
                        display_invalid_input()

                # Wait for user to see the result before showing menu again
                input("\nPress Enter to continue...")

        except KeyboardInterrupt:
            display_keyboard_interrupt()
            sys.exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")
            sys.exit(1)


def main() -> None:
    """
    Entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()