"""Точка входа: консольное меню."""
import argparse
from rich.console import Console
from src import notes, categories, tags, search, export

console = Console()

def main() -> None:
    parser = argparse.ArgumentParser(prog="notes", description="Менеджер заметок v1.0.0")
    sub = parser.add_subparsers(dest="command")

    # Note commands
    p_note = sub.add_parser("note")
    p_note.add_argument("action", choices=["add", "list", "delete"])
    p_note.add_argument("--title")
    p_note.add_argument("--content")
    p_note.add_argument("--category-id", type=int)

    # Category commands
    p_category = sub.add_parser("category")
    p_category.add_argument("action", choices=["add", "list", "delete"])
    p_category.add_argument("--name")

    # Tag commands
    p_tag = sub.add_parser("tag")
    p_tag.add_argument("action", choices=["add", "list", "delete"])
    p_tag.add_argument("--name")

    # Search commands
    p_search = sub.add_parser("search")
    p_search.add_argument("query")

    # Export commands
    p_export = sub.add_parser("export")
    p_export.add_argument("--format", choices=["json", "csv"], default="json")

    args = parser.parse_args()

    if args.command == "note":
        if args.action == "add":
            note_id = notes.create_note(args.title, args.content, args.category_id)
            console.print(f"[green]Заметка создана с ID: {note_id}[/green]")
        elif args.action == "list":
            for n in notes.list_notes():
                console.print(f"[bold]{n.id}[/bold] {n.title}")
        elif args.action == "delete":
            # TODO: implement delete with note_id
            pass

    elif args.command == "category":
        if args.action == "add":
            cat_id = categories.create_category(args.name)
            console.print(f"[green]Категория создана с ID: {cat_id}[/green]")
        elif args.action == "list":
            for c in categories.list_categories():
                console.print(f"[bold]{c.id}[/bold] {c.name}")
        elif args.action == "delete":
            # TODO: implement delete with category_id
            pass

    elif args.command == "tag":
        if args.action == "add":
            tag_id = tags.create_tag(args.name)
            console.print(f"[green]Тег создан с ID: {tag_id}[/green]")
        elif args.action == "list":
            for t in tags.list_tags():
                console.print(f"[bold]{t.id}[/bold] {t.name}")

    elif args.command == "search":
        results = search.search_notes(args.query)
        for n in results:
            console.print(f"[bold]{n.id}[/bold] {n.title}")

    elif args.command == "export":
        path = export.export_notes(args.format)
        console.print(f"[green]Экспортировано в: {path}[/green]")

if __name__ == "__main__":
    main()