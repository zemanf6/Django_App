"""
models.py
Tento soubor definuje datové modely (třídy), které představují tabulky v databázi.
Každá třída v tomto souboru reprezentuje jednu tabulku a jednotlivé vlastnosti jsou
sloupce této tabulky.
"""

from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100, blank=False)

    def __str__(self):
        return self.name


class TodoItem(models.Model):
    name = models.CharField(max_length=100, blank=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 related_name="todo_items", null=True)

    def __str__(self):
        return self.name


# python manage.py makemigrations
# python manage.py migrate