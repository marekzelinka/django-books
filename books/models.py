from django.db import models


class Author(models.Model):
    class Meta:
        ordering = ["name"]

    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    birth_date = models.DateField(null=True, blank=True)
    biography = models.TextField(blank=True)

    books: models.Manager[Book]

    def __str__(self) -> str:
        return self.name


class Book(models.Model):
    class Meta:
        ordering = ["-publication_date"]
        indexes = [models.Index(fields=["title"]), models.Index(fields=["isbn"])]

    GENRE_CHOICES = [
        ("FIC", "Fiction"),
        ("NON", "Non-Fiction"),
        ("SCI", "Science"),
        ("HIS", "History"),
    ]

    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    publication_date = models.DateField()
    isbn = models.CharField(max_length=13, unique=True)
    genre = models.CharField(max_length=3, choices=GENRE_CHOICES, default="FIC")
    pages = models.PositiveIntegerField(default=0)

    author_id: int
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")

    def __str__(self) -> str:
        return self.title
