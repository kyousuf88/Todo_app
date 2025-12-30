"""CLI argument parser module."""

import argparse


def setup_parser() -> argparse.ArgumentParser:
    """Set up the argument parser with all subcommands."""
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A simple console-based todo application",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # add subcommand
    add_parser = subparsers.add_parser("add", help="Add a new todo")
    add_parser.add_argument("title", help="Title of the todo (required)")
    add_parser.add_argument(
        "--description", "-d", help="Optional description of the todo"
    )

    # list subcommand
    subparsers.add_parser("list", help="List all todos")

    # update subcommand
    update_parser = subparsers.add_parser("update", help="Update a todo")
    update_parser.add_argument("id", type=int, help="ID of the todo to update")
    update_parser.add_argument("--title", help="New title for the todo")
    update_parser.add_argument(
        "--description", "-d", help="New description for the todo"
    )

    # delete subcommand
    delete_parser = subparsers.add_parser("delete", help="Delete a todo")
    delete_parser.add_argument("id", type=int, help="ID of the todo to delete")

    # done subcommand
    done_parser = subparsers.add_parser("done", help="Mark a todo as complete")
    done_parser.add_argument("id", type=int, help="ID of the todo to mark complete")

    # undone subcommand
    undone_parser = subparsers.add_parser("undone", help="Mark a todo as incomplete")
    undone_parser.add_argument("id", type=int, help="ID of the todo to mark incomplete")

    return parser
