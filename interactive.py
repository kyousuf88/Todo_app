#!/usr/bin/env python3
"""Interactive Todo App - Type commands repeatedly while it stays running."""

from src.domain.repository import InMemoryTodoRepository
from src.cli.handlers import (
    handle_add, handle_list, handle_done,
    handle_update, handle_delete, handle_undone
)


def main():
    repo = InMemoryTodoRepository()

    print("=== INTERACTIVE TODO APP ===")
    print("Commands: add, list, done, undone, update, delete, help, exit")
    print()

    while True:
        try:
            # Get user input
            user_input = input("todo> ").strip()

            if not user_input:
                continue

            # Parse command
            parts = user_input.split()
            cmd = parts[0].lower()

            if cmd == "exit" or cmd == "quit":
                print("Goodbye!")
                break

            elif cmd == "help":
                print("""
Commands:
  add "title" [-d "description"]  Add a new todo
  list                             Show all todos
  done ID                          Mark todo as complete
  undone ID                        Mark todo as incomplete
  update ID --title "X" [-d "Y"]   Update todo
  delete ID                        Delete todo
  help                             Show this message
  exit                             Quit
""")

            elif cmd == "add":
                if len(parts) < 2:
                    print("Error: Add requires a title. Example: add \"Buy milk\"")
                    continue
                title = parts[1]
                description = None
                if "-d" in parts:
                    idx = parts.index("-d")
                    if idx + 1 < len(parts):
                        description = parts[idx + 1]
                handle_add(repo, title, description)

            elif cmd == "list":
                handle_list(repo)

            elif cmd == "done":
                if len(parts) < 2:
                    print("Error: Done requires an ID. Example: done 1")
                    continue
                try:
                    todo_id = int(parts[1])
                    handle_done(repo, todo_id)
                except ValueError:
                    print("Error: ID must be a number")

            elif cmd == "undone":
                if len(parts) < 2:
                    print("Error: Undone requires an ID. Example: undone 1")
                    continue
                try:
                    todo_id = int(parts[1])
                    handle_undone(repo, todo_id)
                except ValueError:
                    print("Error: ID must be a number")

            elif cmd == "delete":
                if len(parts) < 2:
                    print("Error: Delete requires an ID. Example: delete 1")
                    continue
                try:
                    todo_id = int(parts[1])
                    handle_delete(repo, todo_id)
                except ValueError:
                    print("Error: ID must be a number")

            elif cmd == "update":
                print("Error: Update command not fully implemented yet")

            else:
                print(f"Unknown command: {cmd}. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
