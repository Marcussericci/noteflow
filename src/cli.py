"""Точка входа: консольное меню."""
import argparse
from rich.console import Console
from src import notes, categories, tags, search, export

console = Console()

def main() -> None:
    parser = argparse.ArgumentParser(prog="notes", description="Менеджер заметок v1.0.0")
    sub = parser.add_subparsers(dest="command")

    p_note = sub.add_parser("note")
    p_note.add_argument("action", choices=["add", "list", "delete"])
    p_note.add_argument("--title")
    p_note.add_argument("--content")

    args = parser.parse_args()
    if args.command == "note" and args.action == "list":
        for n in notes.list_notes():
            console.print(f"[bold]{n.id}[/bold] {n.title}")

if __name__ == "__main__":
    main()