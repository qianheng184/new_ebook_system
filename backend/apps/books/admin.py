from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'category', 'status', 'stock_available', 'borrow_count')
    list_filter = ('category', 'status', 'created_at')
    search_fields = ('title', 'author', 'isbn')
    readonly_fields = ('borrow_count', 'view_count', 'created_at', 'updated_at')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'author', 'isbn', 'publisher', 'publish_year')
        }),
        ('分类和封面', {
            'fields': ('category', 'cover', 'description')
        }),
        ('库存信息', {
            'fields': ('stock_total', 'stock_available', 'status')
        }),
        ('统计信息', {
            'fields': ('borrow_count', 'view_count', 'created_at', 'updated_at')
        }),
    )