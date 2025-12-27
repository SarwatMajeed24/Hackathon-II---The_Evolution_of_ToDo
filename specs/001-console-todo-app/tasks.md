---
description: "Task list for Console Todo App implementation"
---

# Tasks: Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/, tests/, pyproject.toml, README.md
- [ ] T002 [P] Initialize Python 3.13+ project with UV dependencies
- [ ] T003 [P] Configure linting and formatting tools (black, flake8, mypy)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/models.py with validation for title, description, status, timestamps
- [x] T005 [P] Implement in-memory storage manager in src/storage.py with create, read, update, delete, toggle operations
- [x] T006 [P] Create UI functions in src/ui.py for input/output, menu display, error handling
- [x] T007 Create command handlers in src/commands.py for each user story functionality
- [x] T008 Configure main application loop in src/main.py with menu navigation
- [x] T009 Setup pyproject.toml with dependencies and project configuration

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Implement the ability for users to add new tasks with title and optional description

**Independent Test**: User can add a task with title and optional description, see confirmation of creation with unique ID, and return to main menu.

### Implementation for User Story 1

- [x] T010 [P] [US1] Implement Task model validation for title (1-200 chars) and description (0-1000 chars) in src/models.py
- [x] T011 [P] [US1] Implement task creation in storage.py with unique ID assignment and timestamp management
- [x] T012 [US1] Implement add task UI functions in src/ui.py for input prompts and confirmation display
- [x] T013 [US1] Implement add task command handler in src/commands.py
- [x] T014 [US1] Integrate add task functionality into main menu in src/main.py
- [x] T015 [US1] Add input validation and error handling for empty titles and length constraints

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Implement the ability for users to see all their tasks with formatted display showing ID, title, status, and creation date

**Independent Test**: User can view all tasks in a formatted list showing ID, title, status, and creation date with visual indicators for completed vs pending tasks.

### Implementation for User Story 2

- [x] T016 [P] [US2] Implement formatted display function in src/ui.py for task list with visual indicators (✓/○)
- [x] T017 [US2] Implement view all tasks function in storage.py to retrieve all tasks
- [x] T018 [US2] Implement view tasks command handler in src/commands.py
- [x] T019 [US2] Integrate view tasks functionality into main menu in src/main.py
- [x] T020 [US2] Add empty state handling and proper date formatting in src/ui.py

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Implement the ability for users to toggle task status between pending and complete with appropriate timestamp updates

**Independent Test**: User can select a task by ID and toggle its status between pending and complete, with appropriate timestamp updates.

### Implementation for User Story 3

- [x] T021 [P] [US3] Implement status toggle function in storage.py with timestamp management (completed_at/updated_at)
- [x] T022 [US3] Implement mark task UI functions in src/ui.py for ID input and status confirmation
- [x] T023 [US3] Implement mark task command handler in src/commands.py
- [x] T024 [US3] Integrate mark task functionality into main menu in src/main.py
- [x] T025 [US3] Add validation for task existence and proper status transitions

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Implement the ability for users to update existing task details (title and description) while preserving other attributes

**Independent Test**: User can select a task by ID and modify its title or description while preserving other attributes.

### Implementation for User Story 4

- [x] T026 [P] [US4] Implement update task function in storage.py with title/description validation and timestamp updates
- [x] T027 [US4] Implement update task UI functions in src/ui.py for ID input, current details display, and update prompts
- [x] T028 [US4] Implement update task command handler in src/commands.py
- [x] T029 [US4] Integrate update task functionality into main menu in src/main.py
- [x] T030 [US4] Add validation for task existence and input constraints

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Implement the ability for users to delete tasks with confirmation to prevent accidental removal

**Independent Test**: User can select a task by ID, confirm deletion, and have the task permanently removed from the list.

### Implementation for User Story 5

- [x] T031 [P] [US5] Implement delete task function in storage.py with task removal
- [x] T032 [US5] Implement delete task UI functions in src/ui.py for ID input, confirmation prompt, and deletion confirmation
- [x] T033 [US5] Implement delete task command handler in src/commands.py
- [x] T034 [US5] Integrate delete task functionality into main menu in src/main.py
- [x] T035 [US5] Add validation for task existence and confirmation handling

---

## Phase 8: User Story 6 - Navigate Application Menu (Priority: P1)

**Goal**: Implement a clear menu system that allows users to easily navigate between all application features

**Independent Test**: User can see all available options clearly and navigate between features using numeric input.

### Implementation for User Story 6

- [x] T036 [P] [US6] Implement main menu display function in src/ui.py with clear options and formatting
- [x] T037 [US6] Implement menu navigation logic in src/main.py with proper input validation
- [x] T038 [US6] Add menu input validation and error handling for invalid choices
- [x] T039 [US6] Implement graceful exit functionality with goodbye message
- [x] T040 [US6] Add input validation for non-numeric input and out-of-range choices

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T041 [P] Add comprehensive error handling throughout all modules to prevent crashes
- [x] T042 [P] Add proper exception handling for invalid inputs and edge cases
- [x] T043 [P] Add keyboard interrupt (Ctrl+C) handling with graceful exit
- [x] T044 [P] Add type hints to all functions in all modules
- [x] T045 [P] Add docstrings to all public functions and classes
- [x] T046 [P] Add README.md with setup and usage instructions
- [x] T047 [P] Add CLAUDE.md with Claude Code instructions
- [x] T048 [P] Add pyproject.toml with proper dependencies (colorama if used)
- [x] T049 [P] Performance optimization for handling up to 1000 tasks
- [x] T050 [P] Run quickstart.md validation to ensure setup works properly
- [x] T051 Verify constitution compliance across all implementations
- [x] T052 Ensure type hints and docstrings meet standards
- [x] T053 Confirm AI-Native Architecture compliance (Claude Code implementation)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 6 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

### Constitution Compliance Checks

- [ ] Each task follows spec-first development (based on spec.md and plan.md)
- [ ] All implementation tasks use Claude Code (no manual coding without specs)
- [ ] Database operations use SQLModel (no raw SQL) - N/A for in-memory storage
- [ ] All tables include user_id for multi-tenancy - N/A for Phase I
- [ ] All queries filter by user_id - N/A for Phase I
- [ ] Code includes proper type hints and docstrings
- [ ] Implementation follows technology stack for current phase

---

## Implementation Strategy

### MVP First (User Stories 1-3 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Tasks)
5. Complete Phase 5: User Story 3 (Mark Task)
6. **STOP and VALIDATE**: Test core functionality independently
7. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Add User Story 6 → Test independently → Deploy/Demo
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:
1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Stories 1 & 2
   - Developer B: User Stories 3 & 4
   - Developer C: User Stories 5 & 6
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence