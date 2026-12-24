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
            if not args.title:
                console.print("[red]Укажите --title для удаления[/red]")
                return

            all_notes = notes.list_notes()
            found = [n for n in all_notes if n.title == args.title]

            if not found:
                console.print(f"[red]Заметка с заголовком '{args.title}' не найдена[/red]")
                return

            for n in found:
                if notes.delete_note(n.id):
                    console.print(f"[green]Удалена заметка [{n.id}]: {n.title}[/green]")
                else:
                    console.print(f"[red]Не удалось удалить заметку [{n.id}]: {n.title}[/red]")

    elif args.command == "category":
        if args.action == "add":
            cat_id = categories.create_category(args.name)
            console.print(f"[green]Категория создана с ID: {cat_id}[/green]")
        elif args.action == "list":
            for c in categories.list_categories():
                console.print(f"[bold]{c.id}[/bold] {c.name}")
        elif args.action == "delete":
            if not args.name:
                console.print("[red]Укажите --name для удаления[/red]")
                return

            all_categories = categories.list_categories()
            found = [c for c in all_categories if c.name == args.name]

            if not found:
                console.print(f"[red]Категория с названием '{args.name}' не найдена[/red]")
                return

            for c in found:
                if categories.delete_category(c.id):
                    console.print(f"[green]Удалена категория [{c.id}]: {c.name}[/green]")
                else:
                    console.print(f"[red]Не удалось удалить категорию [{c.id}]: {c.name}[/red]")

    elif args.command == "tag":
        if args.action == "add":
            tag_id = tags.create_tag(args.name)
            console.print(f"[green]Тег создан с ID: {tag_id}[/green]")
        elif args.action == "list":
            for t in tags.list_tags():
                console.print(f"[bold]{t.id}[/bold] {t.name}")
        elif args.action == "delete":
            if not args.name:
                console.print("[red]Укажите --name для удаления[/red]")
                return

            all_tags = tags.list_tags()
            found = [t for t in all_tags if t.name == args.name]

            if not found:
                console.print(f"[red]Тег с названием '{args.name}' не найден[/red]")
                return
            for t in found:
                if tags.delete_tag(t.id):
                    console.print(f"[green]Удалён тег [{t.id}]: {t.name}[/green]")
                else:
                    console.print(f"[red]Не удалось удалить тег [{t.id}]: {t.name}[/red]")

    elif args.command == "search":
        results = search.find_notes(query=args.query)
        for n in results:
            console.print(f"[bold]{n.id}[/bold] {n.title}")

    elif args.command == "export":
        path = export.export_notes(args.format)
        console.print(f"[green]Экспортировано в: {path}[/green]")

if __name__ == "__main__":
    main()