from typing import Any

from django.core.management import BaseCommand

from books.models import Book


class Command(BaseCommand):
    help = "Retrieves saved books"

    def handle(self, *args: Any, **options: Any) -> str | None:
        books = Book.objects.all()

        for book in books:
            self.stdout.write(f"{book} by {book.author.name}")

        self.stdout.write(self.style.SUCCESS("Successfully retrieved all books!"))
