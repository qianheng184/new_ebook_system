from django_filters import rest_framework as filters
from .models import Book


class BookFilter(filters.FilterSet):
    """图书过滤器"""
    
    search = filters.CharFilter(method='filter_search', label='搜索')
    category = filters.NumberFilter(field_name='category__id', label='分类')
    status = filters.ChoiceFilter(choices=Book.STATUS_CHOICES, label='状态')
    
    class Meta:
        model = Book
        fields = ['search', 'category', 'status']
    
    def filter_search(self, queryset, name, value):
        """搜索过滤（书名、作者、ISBN）"""
        from django.db.models import Q
        return queryset.filter(
            Q(title__icontains=value) |
            Q(author__icontains=value) |
            Q(isbn__icontains=value)
        )
