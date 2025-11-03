from django.contrib import admin
from .models import ChatHistory


@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):
    list_display = ('session_id', 'question', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('question', 'answer', 'session_id')
    readonly_fields = ('created_at',)