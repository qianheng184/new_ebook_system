from django.contrib import admin
from .models import BorrowRecord


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('reader_name', 'book', 'borrow_date', 'due_date', 'status')
    list_filter = ('status', 'borrow_date')
    search_fields = ('reader_name', 'book__title')
    readonly_fields = ('borrow_date', 'return_date')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('book', 'reader_name', 'reader_contact')
        }),
        ('借阅信息', {
            'fields': ('borrow_date', 'due_date', 'return_date', 'status')
        }),
    )