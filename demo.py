#!/usr/bin/env python3
"""Demo script for the Todo App - Phase I in-memory version."""

from src.domain.repository import InMemoryTodoRepository
from src.cli.handlers import handle_add, handle_list, handle_done, handle_update, handle_delete


def main():
    repo = InMemoryTodoRepository()

    print("=== TODO APP DEMO ===\n")

    # Add YOUR todos here - change these to your own:
    handle_add(repo, "Namaz timings", "Fajr, Zuhr, Asr, Maghrib, Isha")
    handle_add(repo, "Groceries shopping", "Milk, Bread, Eggs, Vegetables")
    handle_add(repo, "Exercise", "Morning walk for 30 minutes")
    handle_add(repo, "Read book", "Finish current novel")
    handle_add(repo, "Call family", "Talk to parents")

    # List todos
    print("\n=== TODO LIST ===")
    handle_list(repo)

    # Mark first todo complete
    print("\n=== MARK FIRST TODO COMPLETE ===")
    handle_done(repo, 1)
    handle_list(repo)

    # Update second todo
    print("\n=== UPDATE SECOND TODO ===")
    handle_update(repo, 2, "Shopping", "Milk, Bread, Eggs")
    handle_list(repo)

    # Delete third todo
    print("\n=== DELETE THIRD TODO ===")
    handle_delete(repo, 3)
    handle_list(repo)

    # Error handling demo
    print("\n=== ERROR HANDLING ===")
    handle_done(repo, 99)
    handle_delete(repo, 99)

    print("\n=== DEMO COMPLETE ===")


if __name__ == "__main__":
    main()
