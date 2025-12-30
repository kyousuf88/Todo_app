"""In-memory todo repository module."""

from typing import Protocol

from .todo import Todo
from .exceptions import TodoNotFoundError


class TodoRepository(Protocol):
    """Protocol for todo repository operations."""

    def add(self, title: str, description: str | None = None) -> Todo:
        """Add a new todo with title and optional description."""
        ...

    def all(self) -> list[Todo]:
        """Return all todos."""
        ...

    def get(self, todo_id: int) -> Todo:
        """Get a todo by ID."""
        ...

    def update(self, todo_id: int, title: str | None, description: str | None) -> Todo:
        """Update a todo's title and/or description."""
        ...

    def delete(self, todo_id: int) -> None:
        """Delete a todo by ID."""
        ...

    def mark_complete(self, todo_id: int) -> Todo:
        """Mark a todo as complete."""
        ...

    def mark_incomplete(self, todo_id: int) -> Todo:
        """Mark a todo as incomplete."""
        ...


class InMemoryTodoRepository(TodoRepository):
    """In-memory implementation of TodoRepository."""

    def __init__(self) -> None:
        self._todos: list[Todo] = []
        self._next_id: int = 1

    def add(self, title: str, description: str | None = None) -> Todo:
        """Add a new todo with title and optional description."""
        # Validate and clean title
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")

        # Create todo with sequential ID
        todo = Todo(id=self._next_id, title=title, description=description, completed=False)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def all(self) -> list[Todo]:
        """Return all todos."""
        return list(self._todos)

    def get(self, todo_id: int) -> Todo:
        """Get a todo by ID."""
        todo = self._find_by_id(todo_id)
        if todo is None:
            raise TodoNotFoundError(todo_id)
        return todo

    def update(
        self, todo_id: int, title: str | None, description: str | None
    ) -> Todo:
        """Update a todo's title and/or description."""
        todo = self.get(todo_id)
        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Title cannot be empty")
            todo.title = title
        if description is not None:
            todo.description = description
        return todo

    def delete(self, todo_id: int) -> None:
        """Delete a todo by ID."""
        todo = self.get(todo_id)
        self._todos.remove(todo)

    def mark_complete(self, todo_id: int) -> Todo:
        """Mark a todo as complete."""
        todo = self.get(todo_id)
        todo.completed = True
        return todo

    def mark_incomplete(self, todo_id: int) -> Todo:
        """Mark a todo as incomplete."""
        todo = self.get(todo_id)
        todo.completed = False
        return todo

    def _find_by_id(self, todo_id: int) -> Todo | None:
        """Find a todo by ID."""
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None
