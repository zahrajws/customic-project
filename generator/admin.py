from django.contrib import admin

from .models import MockupTask


@admin.register(MockupTask)
class MockupTaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'text', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['text']
    readonly_fields = ['id', 'created_at', 'completed_at']
    
