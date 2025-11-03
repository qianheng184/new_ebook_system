from django.contrib import admin
from .models import VisitLog


@admin.register(VisitLog)
class VisitLogAdmin(admin.ModelAdmin):
    list_display = ('page', 'ip', 'timestamp')
    list_filter = ('timestamp',)
    search_fields = ('page', 'ip')
    readonly_fields = ('timestamp',)