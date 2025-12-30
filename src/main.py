"""Main entry point for the todo application."""

import sys

from .domain.repository import InMemoryTodoRepository
from .cli.parser import setup_parser
from .cli.handlers import (
    handle_add,
    handle_list,
    handle_update,
    handle_delete,
    handle_done,
    handle_undone,
)


def main() -> int:
    """Main entry point."""
    parser = setup_parser()
    args = parser.parse_args(args=None if sys.argv[1:] else ["--help"])

    # Create repository instance (in-memory, single session)
    repository = InMemoryTodoRepository()

    # Route commands to handlers
    if args.command == "add":
        handle_add(repository, args.title, args.description)
    elif args.command == "list":
        handle_list(repository)
    elif args.command == "update":
        handle_update(repository, args.id, args.title, args.description)
    elif args.command == "delete":
        handle_delete(repository, args.id)
    elif args.command == "done":
        handle_done(repository, args.id)
    elif args.command == "undone":
        handle_undone(repository, args.id)
    else:
        parser.print_help()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
