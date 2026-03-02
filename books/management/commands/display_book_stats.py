from typing import Any

from django.core.management import BaseCommand
from django.db import models

from books.models import Author, Book


class Command(BaseCommand):
    help = "Calculate statistics from saved books and authors"

    def handle(self, *args: Any, **options: Any) -> str | None:
        self.stdout.write("Number of books by each author:")
        author_book_counts = Author.objects.annotate(num_books=models.Count("books"))
        for author in author_book_counts:
            num_books: int = author.num_books  # pyrefly: ignore[missing-attribute]
            self.stdout.write(f"{author.name} has written {num_books} book(s).")

        self.stdout.write()

        # Average number of pages across all books
        avg_pages = Book.objects.aggregate(models.Avg("pages"))
        avg_pages_num = avg_pages["pages__avg"] or 0
        self.stdout.write(f"Average pages per book: {avg_pages_num} page(s).")

        self.stdout.write()

        self.stdout.write("Author with the most books:")
        most_prolific_author = (
            Author.objects.annotate(num_books=models.Count("books"))
            .order_by("-num_books")
            .first()
        )
        if most_prolific_author:
            num_books: int = (
                most_prolific_author.num_books  # pyrefly: ignore[missing-attribute]
                or 0
            )
            print(f"{most_prolific_author.name} has the most books: {num_books}.")

        self.stdout.write()

        self.stdout.write("Total number of pages written by each author:")
        author_page_counts = Author.objects.annotate(
            total_pages=models.Sum("books__pages")
        )
        for author in author_page_counts:
            total_pages: int = (
                author.total_pages or 0  # pyrefly: ignore[missing-attribute]
            )
            print(f"{author.name} has written {total_pages} total pages.")
