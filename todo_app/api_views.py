from .models import Category, TodoItem
from .serializer import TodoItemSerializer, CategorySerializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
# SubTask (Podúkol) - úkol, jméno, JeHotový? (Model, ViewSet, Serializer, Urls)

class TodoItemViewSet(viewsets.ModelViewSet):
    queryset = TodoItem.objects.all()
    serializer_class = TodoItemSerializer

    @action(detail=False, methods=["delete"], url_path="delete_all")
    def delete_all(self, request):
        count, _ = self.get_queryset().delete()

        return Response(
            {"deleted": count},
            status=status.HTTP_200_OK
        )


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    # POST /api/categories/  { "name": "Nákupy" }


# Vytvořte dvě kategorie
# Jednu editujte pomocí PUT
# Vytvořte tři TodoItemy, každý bude mít kategorii
# Editujte todoItem pomocí PUT a pak pomocí PATCH (všimněte si rozdílu)
# Smažte jeden libovolný todoItem

# Vraťte všechny kategorie (GET)
# Vraťe všechny todoItemy
# Vraťte detail jednoho TodoItemu

# Pokuste se dělat chyby (Nevalidní JSON, špatná URL, apod.)