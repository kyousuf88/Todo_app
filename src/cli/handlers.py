"""CLI command handlers module."""

from ..domain.repository import TodoRepository
from ..domain.todo import Todo
from ..domain.exceptions import TodoNotFoundError


def handle_add(repository: TodoRepository, title: str, description: str | None) -> None:
    """Handle the add command."""
    try:
        todo = repository.add(title, description)
        print(f"Created todo {todo.id}: {todo.title}")
    except ValueError as e:
        print(f"Error: {e}")


def handle_list(repository: TodoRepository) -> None:
    """Handle the list command."""
    todos = repository.all()
    if not todos:
        print("No todos yet. Use 'todo add' to create one.")
        return

    # Print header
    print("ID | Title         | Status")
    print("-- | ------------- | ------")

    # Print each todo
    for todo in todos:
        status = "[X]" if todo.completed else "[ ]"
        title = todo.title[:13] + ".." if len(todo.title) > 15 else todo.title
        print(f"{todo.id:2} | {title:13} | {status}")


def handle_update(
    repository: TodoRepository, todo_id: int, title: str | None, description: str | None
) -> None:
    """Handle the update command."""
    try:
        todo = repository.update(todo_id, title, description)
        print(f"Updated todo {todo.id}: {todo.title}")
    except (ValueError, TodoNotFoundError) as e:
        print(f"Error: {e}")


def handle_delete(repository: TodoRepository, todo_id: int) -> None:
    """Handle the delete command."""
    try:
        repository.delete(todo_id)
        print(f"Deleted todo {todo_id}")
    except TodoNotFoundError as e:
        print(f"Error: {e}")


def handle_done(repository: TodoRepository, todo_id: int) -> None:
    """Handle the done command."""
    try:
        todo = repository.mark_complete(todo_id)
        print(f"Marked todo {todo.id} as complete")
    except TodoNotFoundError as e:
        print(f"Error: {e}")


def handle_undone(repository: TodoRepository, todo_id: int) -> None:
    """Handle the undone command."""
    try:
        todo = repository.mark_incomplete(todo_id)
        print(f"Marked todo {todo.id} as incomplete")
    except TodoNotFoundError as e:
        print(f"Error: {e}")
