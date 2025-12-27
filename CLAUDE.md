# Claude Code Instructions for Console Todo App

## Project Overview
This is a command-line todo application that stores tasks in memory using Python 3.13+. The application implements 5 basic features: Add Task, Delete Task, Update Task, View Task List, and Mark Task as Complete/Incomplete.

## Technology Stack
- **Language**: Python 3.13+
- **Package Manager**: UV
- **Development Tool**: Claude Code
- **Libraries**: Standard library only (datetime, typing, sys, os), with optional colorama for colors

## Code Structure
```
src/
├── __init__.py
├── main.py          # Entry point with main application loop
├── models.py        # Task data model with validation
├── storage.py       # In-memory storage manager
├── commands.py      # Command handlers for each feature
└── ui.py            # User interface functions (input/output)

tests/
├── test_models.py       # Tests for Task model
├── test_storage.py      # Tests for in-memory storage
├── test_commands.py     # Tests for command handlers
└── test_ui.py           # Tests for UI functions

pyproject.toml       # UV configuration and dependencies
README.md            # Setup and usage instructions
CLAUDE.md            # Claude Code instructions
.specify/            # Spec-Kit configuration
```

## Implementation Guidelines
1. **Follow PEP 8** style guidelines for Python code
2. **Include type hints** for all function signatures
3. **Add docstrings** for all public functions and classes
4. **Use the task reference header** comment in every implementation file:
   ```python
   """
   [Task]: T-XXX
   [From]: speckit.specify §X.X, speckit.plan §X.X
   [Purpose]: Brief description
   """
   ```
5. **Implement comprehensive input validation** with clear error messages
6. **Handle all errors gracefully** without crashing the application
7. **Follow the data model** specifications exactly

## Key Requirements
- Support up to 1000 tasks in memory
- Application startup time < 1 second
- All operations complete instantly (< 100ms)
- Clear visual indicators for task status (○ for pending, ✓ for complete)
- Confirmation prompts for destructive operations
- Proper timestamp management for created_at, updated_at, and completed_at

## Files to Implement
1. `src/models.py` - Task model with validation
2. `src/storage.py` - In-memory storage manager
3. `src/ui.py` - User interface functions
4. `src/commands.py` - Command handlers
5. `src/main.py` - Main application loop with menu system
6. Test files in the `tests/` directory
7. `pyproject.toml` - Project dependencies and configuration
8. `README.md` - Setup and usage instructions