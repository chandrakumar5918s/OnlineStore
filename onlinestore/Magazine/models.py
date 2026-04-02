from django.db import models

# Create your models here.


class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(null=True)

    def __str__(self):
        return self.name


class AuthorProfile(models.Model):
    author = models.OneToOneField(Author, on_delete=models.CASCADE)
    website = models.URLField(null=True)
    fullname = models.CharField(max_length=100, null=True)
    address = models.TextField(null=True)

    def __str__(self):
        return f"Profile of {self.author.name}"


class Book(models.Model):
    title = models.CharField(max_length=200)
    summary = models.TextField(null=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    published_date = models.DateField(null=True)
    number_of_pages = models.PositiveIntegerField(null=True)

    def __str__(self):
        return self.title


# many to many field
class Genre(models.Model):
    name = models.CharField(max_length=100)
    books = models.ManyToManyField(Book, related_name="books")

    def __str__(self):
        return self.name
