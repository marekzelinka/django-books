from typing import Any

from django.core.management import BaseCommand

from books.models import Author, Book


class Command(BaseCommand):
    help = "Seeds the database with author and book"

    def handle(self, *args: Any, **options: Any) -> str | None:
        jane_austen = Author.objects.create(
            name="Jane Austen",
            birth_date="1775-12-16",
            biography="English novelist known for her six major novels.",
        )

        Book.objects.create(
            title="Pride and Prejudice",
            author=jane_austen,
            publication_date="1813-01-28",
            isbn="9780141439518",
            genre="FIC",
            pages=432,
        )

        self.stdout.write(self.style.SUCCESS("Successfully created author and book!"))
