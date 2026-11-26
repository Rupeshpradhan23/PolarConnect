from django.contrib import admin
from .models import EducationalResource


@admin.register(EducationalResource)
class EducationalResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'resource_type', 'difficulty_level', 'category', 'author', 'status', 'created_at')
    list_filter = ('status', 'resource_type', 'difficulty_level', 'category')
    search_fields = ('title', 'author', 'content')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Resource Information', {
            'fields': ('title', 'category', 'resource_type', 'difficulty_level', 'author')
        }),
        ('Content', {
            'fields': ('content',)
        }),
        ('Status & Timestamps', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )
