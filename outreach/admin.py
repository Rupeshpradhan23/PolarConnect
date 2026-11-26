from django.contrib import admin
from .models import OutreachEvent


@admin.register(OutreachEvent)
class OutreachEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_type', 'event_date', 'location', 'organizer', 'status')
    list_filter = ('status', 'event_type', 'event_date')
    search_fields = ('title', 'organizer', 'location', 'description')
    date_hierarchy = 'event_date'
    ordering = ('event_date',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Event Information', {
            'fields': ('title', 'event_type', 'description', 'organizer')
        }),
        ('Schedule & Location', {
            'fields': ('event_date', 'location', 'registration_url')
        }),
        ('Status & Timestamps', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )
