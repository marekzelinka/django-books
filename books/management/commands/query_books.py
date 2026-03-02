from typing import Any

from django.core.management import BaseCommand

from books.models import Book


class Command(BaseCommand):
    help = "Retrieves saved books and print book title and author's name"

    def handle(self, *args: Any, **options: Any) -> str | None:
        books = Book.objects.all()

        for book in books:
            self.stdout.write(f"{book.title} by {book.author.name}")
