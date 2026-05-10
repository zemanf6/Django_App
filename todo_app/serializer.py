from rest_framework import serializers
from .models import TodoItem, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class TodoItemSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True, required=False
    )

    category = CategorySerializer(read_only=True)

    class Meta:
        model = TodoItem
        fields = ['id', 'name', 'category_id', 'category']