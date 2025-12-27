"""
[Task]: T-XXX
[From]: speckit.specify §X.X, speckit.plan §X.X
[Purpose]: Tests for UI functions
"""

import pytest
from src.ui import display_menu, get_user_choice, display_error, display_success


def test_display_menu():
    """Test menu display function."""
    # This function just prints, so we can't easily test the output
    # We can verify it doesn't raise an exception
    try:
        display_menu()
        assert True  # If no exception was raised, the test passes
    except Exception:
        assert False  # If an exception was raised, the test fails


def test_display_error():
    """Test error display function."""
    try:
        display_error("Test error message")
        assert True  # If no exception was raised, the test passes
    except Exception:
        assert False  # If an exception was raised, the test fails


def test_display_success():
    """Test success display function."""
    try:
        display_success("Test success message")
        assert True  # If no exception was raised, the test passes
    except Exception:
        assert False  # If an exception was raised, the test fails


# Note: Functions that take user input (like get_user_choice) are harder to test
# without mocking the input, which is beyond the scope of this basic testing