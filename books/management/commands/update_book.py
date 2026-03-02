from typing import Any

from django.core.management import BaseCommand, CommandError, CommandParser

from books.models import Book


class Command(BaseCommand):
    help = "Queries book by title and updates page count"

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument("id", type=int)
        parser.add_argument("pages", type=int)

    def handle(self, *args: Any, **options: Any) -> str | None:
        book_id: int = options["id"]
        updated_pages: int = options["pages"]

        try:
            book = Book.objects.get(pk=book_id)

            self.stdout.write(f"Before: {book.title}, Pages: {book.pages}")

            book.pages = updated_pages
            book.save()

            book.refresh_from_db()

            self.stdout.write(f"After: {book.title}, Pages: {book.pages}")
        except Book.DoesNotExist:
            raise CommandError(f'Book "{book_id}" does not exist')
