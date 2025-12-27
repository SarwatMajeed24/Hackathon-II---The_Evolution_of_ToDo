# Data Model: Console Todo App

## Overview
Data model for the console todo application with in-memory storage.

## Task Entity

### Attributes
| Field | Type | Required | Constraints | Default | Description |
|-------|------|----------|-------------|---------|-------------|
| id | int | Yes | Auto-increment, unique | Auto | Unique identifier for the task |
| title | str | Yes | 1-200 characters | None | Task title/description |
| description | str | No | 0-1000 characters | "" | Optional detailed description |
| status | str | Yes | "pending" or "complete" | "pending" | Current task status |
| created_at | datetime | Yes | ISO format | Now | Timestamp when task was created |
| updated_at | datetime | Yes | ISO format | Now | Timestamp when task was last updated |
| completed_at | datetime | No | ISO format, only if complete | None | Timestamp when task was marked complete |

### Example Task Object
```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread, fruits",
    "status": "pending",
    "created_at": "2025-12-27T14:30:00",
    "updated_at": "2025-12-27T14:30:00",
    "completed_at": None
}
```

## Storage Model

### In-Memory Storage Structure
```python
# List of Task objects
tasks: List[Dict] = []

# Next available ID (auto-increment)
next_id: int = 1
```

### Storage Operations
- **Create**: Add new task to list, assign next available ID, increment next_id
- **Read**: Filter tasks by ID or return all tasks
- **Update**: Find task by ID, update fields, update updated_at timestamp
- **Delete**: Remove task from list by ID
- **Toggle Status**: Find task by ID, update status and timestamps accordingly

## Validation Rules

### Title Validation
- Required field
- Length: 1-200 characters
- Cannot be empty or whitespace only

### Description Validation
- Optional field
- Length: 0-1000 characters
- If provided, can be truncated to 1000 characters with warning

### Status Validation
- Required field
- Must be either "pending" or "complete"
- Case-sensitive validation

### ID Validation
- Must be positive integer
- Must exist in current task list
- Auto-generated for new tasks

## State Transitions

### Status Transitions
```
"pending" → "complete" (when marking task as done)
  - Set completed_at to current timestamp
  - Update updated_at to current timestamp

"complete" → "pending" (when unmarking task)
  - Set completed_at to None
  - Update updated_at to current timestamp
```

## Data Integrity Rules

### Timestamp Management
- `created_at`: Set only when task is created, never modified
- `updated_at`: Updated whenever task is modified (create, update, status change)
- `completed_at`: Set when status changes to "complete", cleared when status changes to "pending"

### Unique ID Constraint
- Each task must have a unique ID
- IDs are auto-incremented
- No ID reuse after deletion