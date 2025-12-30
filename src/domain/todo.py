"""Todo entity module."""

from dataclasses import dataclass


@dataclass
class Todo:
    """Represents a task to be tracked."""

    id: int
    title: str
    description: str | None
    completed: bool
