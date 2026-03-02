import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_books.settings")
django.setup()

from books.models import Author, Book  # noqa: E402


def main() -> None:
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

    print("Created author and book successfully!")


if __name__ == "__main__":
    main()
