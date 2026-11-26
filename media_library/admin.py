from django.contrib import admin
from .models import MediaItem


@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'media_type', 'category', 'source', 'status', 'created_at')
    list_filter = ('status', 'media_type', 'category')
    search_fields = ('title', 'description', 'source')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Media Information', {
            'fields': ('title', 'category', 'media_type', 'description', 'source')
        }),
        ('Media Source', {
            'fields': ('media_url', 'media_file')
        }),
        ('Status & Timestamps', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )
