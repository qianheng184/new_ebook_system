from django.contrib import admin
from .models import LibraryConfig


@admin.register(LibraryConfig)
class LibraryConfigAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_phone', 'ai_enabled', 'updated_at')
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'logo')
        }),
        ('联系方式', {
            'fields': ('contact_phone', 'contact_email', 'address', 'opening_hours')
        }),
        ('系统参数', {
            'fields': ('borrow_days', 'max_borrow_books')
        }),
        ('AI配置', {
            'fields': ('ai_enabled', 'openai_api_key', 'openai_model', 'ai_temperature')
        }),
    )