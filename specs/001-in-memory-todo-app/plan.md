# Implementation Plan: In-Memory Console Todo Application

**Branch**: `001-in-memory-todo-app` | **Date**: 2025-12-30 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-in-memory-todo-app/spec.md`

## Summary

Build a console-based, in-memory Todo application in Python 3.13+ that implements 5 core CRUD operations. The architecture enforces clean separation between domain logic (pure business rules) and CLI layer (user interaction). All state exists only in memory with sequential integer IDs starting at 1. The CLI uses a single command with subcommands pattern (`todo add`, `todo list`, etc.).

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (argparse for CLI)
**Storage**: In-memory (no persistence)
**Testing**: Python unittest (standard library)
**Target Platform**: Console (terminal)
**Project Type**: Single project
**Performance Goals**: <1 second response time for all operations
**Constraints**: No files, no databases, no async, no networking
**Scale/Scope**: Single user, single session, single process

## Constitution Check

*GATE: Must pass before implementation begins.*

| Principle | Status | Notes |
|-----------|--------|-------|
| III. Spec-First Development | PASS | Spec exists, approved, clarified |
| IV. Scope Lock (Phase I Only) | PASS | Only 5 capabilities, no forbidden features |
| V. Required Functional Capabilities | PASS | All 5 operations covered in spec |
| Domain Rules | PASS | In-memory only, sequential IDs |
| Error Handling Policy | PASS | User-friendly messages, no stack traces |

## Architecture Overview

### High-Level Design

```
┌─────────────────────────────────────────────────────────────┐
│                     User (Terminal)                         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    CLI Layer (cli/)                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  argparse-based argument parsing                    │    │
│  │  Command routing to handlers                        │    │
│  │  Input/output formatting                            │    │
│  │  Error message display                              │    │
│  └─────────────────────────────────────────────────────┘    │
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                  Domain Layer (domain/)                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  TodoRepository (in-memory storage)                 │    │
│  │  Todo (entity with id, title, description, done)   │    │
│  │  Business rules and validation                      │    │
│  │  ID generation                                      │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

### Layer Separation Principles

| Layer | Responsibility | Must NOT |
|-------|----------------|----------|
| **CLI** | Parse arguments, format output, handle errors, route commands | Contain business logic, validate domain rules, manage state |
| **Domain** | Store todos, apply business rules, generate IDs, validate inputs | Know about CLI, format text for users, handle sys.argv |

## Module and Responsibility Breakdown

### Source Structure

```
src/
├── __init__.py
├── domain/
│   ├── __init__.py
│   ├── todo.py          # Todo entity (data class)
│   ├── repository.py    # TodoRepository (in-memory storage)
│   └── exceptions.py    # Domain exceptions (TodoNotFoundError)
├── cli/
│   ├── __init__.py
│   ├── parser.py        # argparse configuration
│   └── handlers.py      # Command handlers (add, list, update, delete, done)
└── main.py              # Entry point
```

### Module Responsibilities

| Module | Responsibility |
|--------|----------------|
| `domain/todo.py` | Todo dataclass with id, title, description, completed |
| `domain/repository.py` | In-memory list of todos, ID counter, CRUD operations |
| `domain/exceptions.py` | TodoNotFoundError exception |
| `cli/parser.py` | ArgumentParser setup, subcommand configuration |
| `cli/handlers.py` | Functions that call domain layer and format output |
| `main.py` | Parse args, instantiate repository, dispatch to handlers |

## Command Flows

### Flow Diagram for Each Operation

```
User Input → argparse → CLI Handler → Domain Layer → Repository → Return → Format Output → User
              │           │              │              │
              │           │              │              │
          Parse args   Validate     Apply rules    Access storage
                       inputs        or raise
```

### Individual Command Flows

#### 1. `todo add "Title" ["Description"]`

```
User: todo add "Buy milk"
    │
    ▼
parser.py: Parse args (subcommand="add", title="Buy milk", description=None)
    │
    ▼
handlers.py: handler_add(repository, title, description)
    │
    ▼
domain/validation: title = title.strip(); if not title: raise ValueError
    │
    ▼
repository.py: next_id = counter; todos.append(Todo(id, title, description, False))
    │
    ▼
handlers.py: Format "Created todo 1: Buy milk"
    │
    ▼
Output: "Created todo 1: Buy milk"
```

#### 2. `todo list`

```
User: todo list
    │
    ▼
parser.py: Parse args (subcommand="list")
    │
    ▼
handlers.py: handler_list(repository)
    │
    ▼
repository.py: Return all todos
    │
    ▼
handlers.py: Format output (table or "No todos" message)
    │
    ▼
Output:
ID | Title    | Status
1  | Buy milk | [ ]
2  | Clean    | [X]
```

#### 3. `todo update 1 --title "New Title" [--description "New desc"]`

```
User: todo update 1 --title "New Title"
    │
    ▼
parser.py: Parse args (subcommand="update", id=1, title="New Title", description=None)
    │
    ▼
handlers.py: handler_update(repository, id, title, description)
    │
    ▼
domain/validation: Validate id is positive integer
    │
    ▼
repository.py: Find todo by id; if not found raise TodoNotFoundError
                 Update fields (only those provided)
    │
    ▼
handlers.py: Format "Updated todo 1"
    │
    ▼
Output: "Updated todo 1"
```

#### 4. `todo delete 1`

```
User: todo delete 1
    │
    ▼
parser.py: Parse args (subcommand="delete", id=1)
    │
    ▼
handlers.py: handler_delete(repository, id)
    │
    ▼
domain/validation: Validate id is positive integer
    │
    ▼
repository.py: Find todo by id; if not found raise TodoNotFoundError
                 Remove from list
    │
    ▼
handlers.py: Format "Deleted todo 1"
    │
    ▼
Output: "Deleted todo 1"
```

#### 5. `todo done 1` / `todo undone 1`

```
User: todo done 1
    │
    ▼
parser.py: Parse args (subcommand="done" or "undone", id=1)
    │
    ▼
handlers.py: handler_mark(repository, id, completed=True/False)
    │
    ▼
domain/validation: Validate id is positive integer
    │
    ▼
repository.py: Find todo by id; if not found raise TodoNotFoundError
                 Update completed field
    │
    ▼
handlers.py: Format "Marked todo 1 as complete"
    │
    ▼
Output: "Marked todo 1 as complete"
```

## Architectural Decisions

### ADR-001: In-Memory Data Structure Choice

**Decision**: Use Python list with dictionary index for O(1) lookup by ID.

**Options Considered**:
| Option | Pros | Cons |
|--------|------|------|
| List of Todo objects | Simple, ordered, small memory | O(n) lookup by ID |
| Dict[int, Todo] | O(1) lookup | No guaranteed order |
| List + Dict hybrid | O(1) lookup + ordered iteration | Slightly more complex |

**Choice**: List of Todo objects with linear search.

**Rationale**:
- For expected usage (<100 todos), O(n) lookup is negligible
- Natural iteration order matches ID order (1, 2, 3, ...)
- Simplest implementation reduces bug risk
- Matches beginner-friendly nature of project

**Traceability**: FR-003, FR-004, FR-005, FR-006

---

### ADR-002: Todo ID Generation Strategy

**Decision**: Sequential integer counter starting at 1, never reused.

**Options Considered**:
| Option | Pros | Cons |
|--------|------|------|
| Sequential 1, 2, 3... | Simple, predictable, user-friendly | Gaps if deletes occur |
| UUID | Unique, no coordination needed | Not user-friendly, long |
| Timestamp-based | Unique, chronological | Not sequential, complex |

**Choice**: Sequential integer starting at 1.

**Rationale**:
- Matches clarified spec (Q1: Sequential integer starting at 1)
- User-friendly for beginner target audience
- Simple mental model ("item 1", "item 2")
- Clear error messages possible ("Todo 5 not found")

**Stability Guarantee**: ID assigned once at creation, never changes. IDs are never reused even if previous todos are deleted.

**Traceability**: FR-002, Q1 Clarification

---

### ADR-003: Domain-CLI Separation Boundary

**Decision**: Domain layer knows nothing about CLI; CLI layer only calls domain APIs.

**Boundary Rules**:

| Layer | Can Do | Must NOT Do |
|-------|--------|-------------|
| **Domain** | Validate inputs, store data, apply rules, raise exceptions | Format output, import argparse, read sys.argv |
| **CLI** | Parse args, call domain APIs, format results, catch exceptions | Implement business logic, validate domain rules |

**Implementation Pattern**:

```python
# domain/repository.py (domain layer)
class TodoRepository:
    def add(self, title: str, description: str | None) -> Todo:
        # Pure business logic
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")
        # ... create and return Todo
```

```python
# cli/handlers.py (CLI layer)
def handle_add(args):
    try:
        todo = repository.add(args.title, args.description)
        print(f"Created todo {todo.id}: {todo.title}")
    except ValueError as e:
        print(f"Error: {e}")  # User-friendly message
```

**Traceability**: SC-006 (Domain logic cleanly separated from CLI)

---

### ADR-004: Error Handling Strategy

**Decision**:分层错误处理 with user-friendly messages, no stack traces.

**Error Taxonomy**:

| Error Type | Source | Handling | Message Style |
|------------|--------|----------|---------------|
| ValidationError | Domain | Caught in CLI, displayed to user | "Error: Title cannot be empty" |
| TodoNotFoundError | Domain | Caught in CLI, displayed to user | "Error: Todo 5 not found. Use 'todo list' to see available IDs." |
| ParseError | CLI | argparse handles, displayed | argparse default (helpful) |
| Unexpected | All | Catch-all, display generic message | "An unexpected error occurred" |

**Error Message Guidelines**:
- User-friendly with guidance (per Q5 clarification)
- No technical jargon or stack traces
- Actionable suggestions when possible
- Consistent format: "Error: [clear message]"

**Traceability**: FR-007, FR-008, FR-009, SC-003, SC-005, Q5 Clarification

---

### ADR-005: Project Folder and Module Layout

**Decision**: Flat structure under `/src` with clear domain/cli separation.

**Layout**:

```
src/
├── __init__.py              # Makes src a package
├── main.py                  # Entry point: parse_args, dispatch
├── domain/
│   ├── __init__.py          # Exports Todo, TodoRepository, exceptions
│   ├── todo.py              # Todo dataclass
│   ├── repository.py        # InMemoryTodoRepository
│   └── exceptions.py        # TodoNotFoundError
└── cli/
    ├── __init__.py          # Exports handlers, setup_parser
    ├── parser.py            # ArgumentParser configuration
    └── handlers.py          # Command handler functions
```

**Rationale**:
- Follows Python project conventions
- Clear separation of concerns
- Easy to navigate for beginners
- Scalable if Phase II adds features
- Matches constitution requirement ("clean Python project conventions under /src")

**Import Structure**:

```python
# main.py
from domain import TodoRepository, TodoNotFoundError
from cli import setup_parser, handle_add, handle_list, ...

# cli/handlers.py
from domain import TodoRepository, Todo, TodoNotFoundError
```

**Traceability**: SC-007 (Code structure follows Python conventions)

## Specification-to-Code Traceability

| FR | Requirement | Module | Function/Class | Test Scenario |
|----|-------------|--------|----------------|---------------|
| FR-001 | Add todo with title/desc | domain/repository.py | `add()` | Test adding valid/invalid todos |
| FR-002 | Assign stable unique ID | domain/repository.py | `add()` (ID counter) | Test ID assignment |
| FR-003 | Display todos | cli/handlers.py | `handle_list()` | Test list output format |
| FR-004 | Update by ID | domain/repository.py | `update()` | Test update operations |
| FR-005 | Delete by ID | domain/repository.py | `delete()` | Test delete and error |
| FR-006 | Mark complete/incomplete | domain/repository.py | `mark_complete()`, `mark_incomplete()` | Test status toggling |
| FR-007 | Validate inputs | domain/repository.py | Validation in `add()`, `update()` | Test invalid input handling |
| FR-008 | Continue after errors | cli/handlers.py | try/except in handlers | Test recovery after errors |
| FR-009 | No stack traces | cli/handlers.py | Exception handling | Verify no tracebacks shown |
| FR-010 | In-memory only | domain/repository.py | InMemoryTodoRepository | Verify no file I/O |

## Testing Strategy

### Test Categories

| Category | Location | Coverage |
|----------|----------|----------|
| Unit Tests | `tests/unit/` | Domain logic (repository, validation) |
| Integration Tests | `tests/integration/` | CLI commands end-to-end |
| Manual Tests | N/A | Interactive CLI validation |

### Test Matrix vs User Stories

| User Story | Automated Test | Manual Test |
|------------|----------------|-------------|
| Create Todo | Unit: add() validation | CLI: `todo add "Test"` |
| List Todos | Unit: list format | CLI: `todo list` output |
| Update Todo | Unit: update changes | CLI: `todo update 1 --title "X"` |
| Delete Todo | Unit: deletion removes | CLI: `todo delete 1` |
| Mark Complete/Incomplete | Unit: status toggle | CLI: `todo done 1`, `todo undone 1` |

### Validation Tests

| Validation | Test Type | Success Criteria |
|------------|-----------|------------------|
| Invalid ID | Unit + Manual | Clear error, no crash |
| Malformed input | Unit + Manual | Validation error shown |
| No persistence | Manual | Restart clears all todos |
| Out-of-scope features | Review | No file/network/async code |
| Performance | Manual | All ops < 1 second |

## Next Steps

1. Review and approve this plan
2. Run `/sp.tasks` to generate implementation tasks
3. Implement in Red-Green-Refactor cycle
4. Validate against spec and success criteria
