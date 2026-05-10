from django import forms
from .models import TodoItem, Category


class TodoItemForm(forms.ModelForm):
    class Meta:
        model = TodoItem
        fields = ['name', 'category'] # Nezapomenout přidat category!


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

# views.py - Views pro Category (List, Create, Update, Delete)
# category_form.html, category_list.html, přidat do base.html odkaz na category