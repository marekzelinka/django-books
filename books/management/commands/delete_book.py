from typing import Any

from django.core.management import BaseCommand, CommandError, CommandParser

from books.models import Book


class Command(BaseCommand):
    help = "Queries book by title and deletes it"

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument("title", type=str)

    def handle(self, *args: Any, **options: Any) -> str | None:
        title: int = options["title"]

        try:
            book = Book.objects.get(title=title)

            self.stdout.write(f"Deleting: {book.title}")

            book.delete()

            # Verify that the book has been deleted
            remaining_books_count = Book.objects.count()

            self.stdout.write(f"Remaining books: {remaining_books_count}")
        except Book.DoesNotExist:
            raise CommandError("Book not found")
