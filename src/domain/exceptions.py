"""Domain exceptions module."""


class TodoNotFoundError(ValueError):
    """Raised when a todo with the given ID is not found."""

    def __init__(self, todo_id: int) -> None:
        self.todo_id = todo_id
        super().__init__(f"Todo {todo_id} not found")
