"""
urls.py
Tento soubor definuje směrování (routing) projektu. Určuje, které URL adresy jsou obsluhovány
jakými view funkcemi nebo třídami. V kořenovém souboru urls.py se zahrnují URL adresy
z jednotlivých aplikací.
"""
from tkinter.font import names

from todo_app.api_views import TodoItemViewSet

"""
URL configuration for todo_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path, include # TADY
from rest_framework.routers import DefaultRouter
from django.views.generic import TemplateView
from todo_app.views import (
    TodoListView, TodoCreateView, TodoUpdateView, TodoDeleteView,
    CategoryListView, CategoryCreateView, CategoryUpdateView, CategoryDeleteView
)
from todo_app.api_views import TodoItemViewSet, CategoryViewSet

router = DefaultRouter()
router.register(r'todos', TodoItemViewSet)
router.register(r'categories', CategoryViewSet)
# router.register(r"subtasks", SubtaskViewSet)

# POST /api/categories/  { "name": "Nákupy" }
urlpatterns = [
    path('api/', include(router.urls)),
    path('', TemplateView.as_view(template_name='todo_app/base.html'), name='index'),

    path('todos/', TodoListView.as_view(), name='todo_list'),
    path('todos/create/', TodoCreateView.as_view(), name="todo_create"),
    path('todos/<int:pk>/edit/', TodoUpdateView.as_view(), name="todo_edit"),
    path('todos/<int:pk>/delete/', TodoDeleteView.as_view(), name="todo_delete"),

    path('categories/', CategoryListView.as_view(), name='category_list'),
    path('categories/create/', CategoryCreateView.as_view(), name="category_create"),
    path('categories/<int:pk>/edit/', CategoryUpdateView.as_view(), name="category_edit"),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name="category_delete")
]

# 1xx - Informační
# 2xx - (200 OK, 201 Created, 204 No Content) - Úspěch
# 3xx - Přesměrovací

# 4xx - Chyby na straně klienta (400 Bad Request, 403 Forbidden, 404 Not Found)
# 5xx - Chyby na straně serveru (500 Internal Server Error)