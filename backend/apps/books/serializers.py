from rest_framework import serializers
from .models import Book
from apps.categories.serializers import CategorySerializer
from apps.categories.models import Category


class BookSerializer(serializers.ModelSerializer):
    """图书序列化器"""
    
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True, required=False
    )
    
    class Meta:
        model = Book
        fields = [
            'id', 'title', 'author', 'isbn', 'publisher', 'publish_year',
            'category', 'category_id', 'cover', 'description',
            'stock_total', 'stock_available', 'borrow_count', 'view_count',
            'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['borrow_count', 'view_count', 'created_at', 'updated_at']


class BookImportSerializer(serializers.Serializer):
    """图书导入序列化器"""
    
    file = serializers.FileField()
    
    def validate_file(self, value):
        if not value.name.endswith('.csv'):
            raise serializers.ValidationError('只支持CSV文件')
        return value
