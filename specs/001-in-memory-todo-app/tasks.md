# Tasks: In-Memory Console Todo Application

**Input**: Design documents from `specs/001-in-memory-todo-app/`
**Prerequisites**: plan.md, spec.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Create src/__init__.py to make src a package
- [x] T003 [P] Create src/domain/__init__.py package file
- [x] T004 [P] Create src/cli/__init__.py package file

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core domain entities and exceptions that ALL user stories depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create Todo dataclass in src/domain/todo.py
- [x] T006 Create TodoNotFoundError exception in src/domain/exceptions.py
- [x] T007 Create InMemoryTodoRepository class in src/domain/repository.py with add(), all(), get(), update(), delete(), mark_complete(), mark_incomplete() stubs

**Checkpoint**: Foundation ready - domain layer complete, user story implementation can now begin

---

## Phase 3: User Story 1 - Create Todo (Priority: P1) 🎯 MVP

**Goal**: Users can add todo items with title (required) and description (optional)

**Independent Test**: Run `python -m src.main add "Buy milk"` and verify todo appears in list with ID 1

- [x] T008 [US1] Implement InMemoryTodoRepository.add() validation (trim whitespace, reject empty)
- [x] T009 [US1] Implement InMemoryTodoRepository.add() ID generation (sequential, starting at 1)
- [x] T010 [US1] Implement InMemoryTodoRepository.add() todo creation and storage
- [x] T011 [US1] Create CLI argument parser in src/cli/parser.py for "add" subcommand
- [x] T012 [US1] Create handle_add() function in src/cli/handlers.py
- [x] T013 [US1] Connect parser to handler in src/cli/handlers.py

**Checkpoint**: User Story 1 complete - users can create todos

---

## Phase 4: User Story 2 - List Todos (Priority: P1)

**Goal**: Users can view all todos with ID, title, description, and completion status

**Independent Test**: Run `python -m src.main list` after creating todos and verify all display correctly

- [x] T014 [US2] Implement InMemoryTodoRepository.all() method
- [x] T015 [US2] Create CLI parser for "list" subcommand in src/cli/parser.py
- [x] T016 [US2] Create handle_list() function in src/cli/handlers.py
- [x] T017 [US2] Format todo list output (ID, title, status indicator [ ]/[X], description if present)

**Checkpoint**: User Story 2 complete - users can list all todos

---

## Phase 5: User Story 3 - Update Todo (Priority: P1)

**Goal**: Users can modify a todo's title and/or description by ID

**Independent Test**: Add a todo, run `update 1 --title "New title"`, then list to verify change

- [x] T018 [US3] Implement InMemoryTodoRepository.get() by ID
- [x] T019 [US3] Implement InMemoryTodoRepository.update() with validation
- [x] T020 [US3] Create CLI parser for "update" subcommand in src/cli/parser.py
- [x] T021 [US3] Create handle_update() function in src/cli/handlers.py

**Checkpoint**: User Story 3 complete - users can update todos

---

## Phase 6: User Story 4 - Delete Todo (Priority: P1)

**Goal**: Users can remove a todo by ID

**Independent Test**: Add todos, delete one, list to verify it's gone

- [x] T022 [US4] Implement InMemoryTodoRepository.delete() by ID
- [x] T023 [US4] Create CLI parser for "delete" subcommand in src/cli/parser.py
- [x] T024 [US4] Create handle_delete() function in src/cli/handlers.py

**Checkpoint**: User Story 4 complete - users can delete todos

---

## Phase 7: User Story 5 - Mark Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle a todo's completion status by ID

**Independent Test**: Add a todo, run `done 1`, list to verify [X], run `undone 1`, list to verify [ ]

- [x] T025 [US5] Implement InMemoryTodoRepository.mark_complete() by ID
- [x] T026 [US5] Implement InMemoryTodoRepository.mark_incomplete() by ID
- [x] T027 [US5] Create CLI parser for "done" and "undone" subcommands in src/cli/parser.py
- [x] T028 [US5] Create handle_done() and handle_undone() functions in src/cli/handlers.py

**Checkpoint**: User Story 5 complete - all 5 required capabilities implemented

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Integration, error handling, and entry point

- [x] T029 Create main.py entry point in src/main.py
- [x] T030 [P] Implement TodoNotFoundError handling in all handlers
- [x] T031 [P] Implement ValueError handling with user-friendly messages
- [x] T032 Verify no stack traces exposed to users (error messages only)
- [x] T033 Verify all operations complete in under 1 second

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|------------|--------|
| Setup (1) | None | Foundational |
| Foundational (2) | Setup | All user stories |
| User Story 1 (3) | Foundational | Can be MVP |
| User Story 2 (4) | Foundational | Independent |
| User Story 3 (5) | Foundational | Independent |
| User Story 4 (6) | Foundational | Independent |
| User Story 5 (7) | Foundational | Independent |
| Polish (8) | All stories | Complete |

### User Story Dependencies

- **User Story 1 (Create)**: Can start after Foundational - No dependencies on other stories
- **User Story 2 (List)**: Can start after Foundational - Can test with US1 todos
- **User Story 3 (Update)**: Can start after Foundational - No dependencies on other stories
- **User Story 4 (Delete)**: Can start after Foundational - No dependencies on other stories
- **User Story 5 (Mark Complete)**: Can start after Foundational - No dependencies on other stories

### Within Each User Story

1. Domain layer methods (repository) before CLI handlers
2. Parser configuration before handlers
3. Handlers connect parser to domain
4. Story complete before moving to next

### Parallel Opportunities

| Phase | Parallel Tasks |
|-------|----------------|
| Setup | T002, T003, T004 can run in parallel |
| Foundational | All can run in parallel (different files) |
| User Story 1 | T008, T009, T010, T011, T012, T013 - mostly parallel |
| User Story 2 | All parallel (different files) |
| User Story 3 | All parallel (different files) |
| User Story 4 | All parallel (different files) |
| User Story 5 | All parallel (different files) |
| Polish | T030, T031 can run in parallel |

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test creating and listing todos
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo
3. Add User Story 2 → Test independently → Demo
4. Add User Story 3 → Test independently → Demo
5. Add User Story 4 → Test independently → Demo
6. Add User Story 5 → Test independently → Demo
7. Polish → Complete Phase I

---

## Notes

- **[P] tasks** = different files, no dependencies
- **[Story] label** = maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- All 5 stories are P1 priority - all required for Phase I completion
