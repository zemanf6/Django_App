"""
views.py
Tento soubor obsahuje view funkce nebo třídy, které obsluhují požadavky uživatelů.
Zpracovávají data, která jsou získána z modelů nebo jiných zdrojů, a vrací odpověď
uživateli (např. HTML stránku nebo JSON).
"""

from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import TodoItem, Category
from .forms import TodoItemForm, CategoryForm


class TodoListView(ListView):
    model = TodoItem
    template_name = 'todo_app/todo_list.html'


class TodoCreateView(CreateView):
    model = TodoItem
    form_class = TodoItemForm
    template_name = 'todo_app/todo_form.html'
    success_url = reverse_lazy('todo_list')


class TodoUpdateView(UpdateView):
    model = TodoItem
    form_class = TodoItemForm
    template_name = 'todo_app/todo_form.html'
    success_url = reverse_lazy('todo_list')


class TodoDeleteView(DeleteView):
    model = TodoItem
    success_url = reverse_lazy('todo_list')
    template_name = 'todo_app/todo_form.html'


class CategoryListView(ListView):
    model = Category
    template_name = 'todo_app/category_list.html'


class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'todo_app/category_form.html'
    success_url = reverse_lazy('category_list')


class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'todo_app/category_form.html'
    success_url = reverse_lazy('category_list')


class CategoryDeleteView(DeleteView):
    model = Category
    success_url = reverse_lazy('category_list')
    template_name = 'todo_app/category_form.html'

