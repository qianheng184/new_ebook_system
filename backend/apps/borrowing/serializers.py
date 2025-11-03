from rest_framework import serializers
from .models import BorrowRecord
from apps.books.serializers import BookSerializer
from apps.books.models import Book


class BorrowRecordSerializer(serializers.ModelSerializer):
    """借阅记录序列化器"""
    
    book = BookSerializer(read_only=True)
    book_id = serializers.PrimaryKeyRelatedField(
        queryset=Book.objects.all(), source='book', write_only=True
    )
    
    class Meta:
        model = BorrowRecord
        fields = [
            'id', 'book', 'book_id', 'reader_name', 'reader_contact',
            'borrow_date', 'due_date', 'return_date', 'status'
        ]
        read_only_fields = ['borrow_date', 'return_date']
