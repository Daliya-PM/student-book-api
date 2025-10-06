from django.db import models

# Create your models here.

class Book(models.Model):
    title=models.CharField(max_length=150)
    author=models.CharField(max_length=100)
    pages=models.PositiveIntegerField()
    published_year=models.PositiveIntegerField()

    def __str__(self):
        return f"{self.title} by {self.author}"


