# Quickstart: Console Todo App

## Setup Instructions

### Prerequisites
- Python 3.13+
- UV package manager

### Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

### Running the Application
```bash
uv run python src/main.py
```

## Usage Guide

### Main Menu Options
1. **Add Task** - Create a new task with title and optional description
2. **View All Tasks** - Display all tasks with status indicators
3. **Update Task** - Modify existing task title or description
4. **Delete Task** - Remove a task with confirmation
5. **Mark Task Complete/Incomplete** - Toggle task status
6. **Exit** - Quit the application

### Example Workflow
1. Start the application: `uv run python src/main.py`
2. Select "1" to add a task
3. Enter task title: "Buy groceries"
4. Enter description (optional): "Milk, eggs, bread"
5. Return to main menu and select "2" to view tasks
6. Select "5" to mark task as complete
7. Select "6" to exit when done

## Key Features
- **Task Management**: Add, update, delete, and mark tasks
- **Status Tracking**: Visual indicators for pending (○) and complete (✓) tasks
- **Data Validation**: Input validation with clear error messages
- **Confirmation Prompts**: Safety checks for destructive operations
- **Session Persistence**: Tasks remain during application session

## Troubleshooting
- If the application fails to start, ensure Python 3.13+ is installed
- If commands don't work, check that you're running from the project root
- For input validation errors, follow the error messages and retry