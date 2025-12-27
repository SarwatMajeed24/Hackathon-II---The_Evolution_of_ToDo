# Command Contracts: Console Todo App

## Overview
This document defines the command interface contracts for the console todo application.

## Command Interface Specifications

### 1. Add Task Command
**Purpose**: Create a new task
**Input**:
- Title (required, 1-200 characters)
- Description (optional, 0-1000 characters)
**Output**:
- Success: Confirmation message with task ID and details
- Error: Appropriate error message and re-prompt

**Contract**:
```
Given user is at main menu,
When user selects "Add Task" option (option 1),
Then system prompts for task title,
When user provides valid title and optional description,
Then system creates task with unique ID and displays confirmation,
And user returns to main menu.
```

### 2. View Tasks Command
**Purpose**: Display all tasks
**Input**: None
**Output**: Formatted table of all tasks with ID, title, status, and creation date

**Contract**:
```
Given user has tasks in the system,
When user selects "View All Tasks" option (option 2),
Then system displays all tasks in formatted table,
With visual indicators for status (○ pending, ✓ complete),
And user returns to main menu.
```

### 3. Update Task Command
**Purpose**: Modify existing task details
**Input**:
- Task ID (required, must exist)
- New title (optional, if provided must be 1-200 characters)
- New description (optional, if provided must be 0-1000 characters)
**Output**:
- Success: Confirmation message with updated details
- Error: Appropriate error message and return to menu

**Contract**:
```
Given user has existing tasks,
When user selects "Update Task" option (option 3),
Then system prompts for task ID,
When user provides valid task ID,
Then system shows current task details and prompts for updates,
When user provides new details,
Then system updates task and displays confirmation,
And user returns to main menu.
```

### 4. Delete Task Command
**Purpose**: Remove a task
**Input**: Task ID (required, must exist)
**Output**: Confirmation of deletion or error message

**Contract**:
```
Given user has existing tasks,
When user selects "Delete Task" option (option 4),
Then system prompts for task ID,
When user provides valid task ID,
Then system shows task details and asks for confirmation,
When user confirms deletion,
Then system removes task and displays confirmation,
And user returns to main menu.
```

### 5. Mark Task Command
**Purpose**: Toggle task status
**Input**: Task ID (required, must exist)
**Output**: Confirmation of status change

**Contract**:
```
Given user has existing tasks,
When user selects "Mark Task Complete/Incomplete" option (option 5),
Then system prompts for task ID,
When user provides valid task ID,
Then system toggles task status and updates timestamps,
And displays confirmation of status change,
And user returns to main menu.
```

### 6. Exit Command
**Purpose**: Quit the application
**Input**: None
**Output**: Graceful application termination

**Contract**:
```
Given user is at main menu,
When user selects "Exit" option (option 6),
Then system terminates gracefully with goodbye message.
```

## Error Handling Contracts

### Input Validation
- Invalid title (empty, too long): Display error message and re-prompt
- Invalid task ID (non-existent): Display error message and return to menu
- Invalid menu choice: Display error message and re-display menu
- Non-numeric input: Display error message and re-display menu

### System Errors
- Unexpected exceptions: Log error, display generic message, return to menu
- Keyboard interrupt (Ctrl+C): Display goodbye message and exit cleanly