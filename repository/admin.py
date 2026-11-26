from django.contrib import admin
from .models import Category, ResearchPaper


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(ResearchPaper)
class ResearchPaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'publication_date', 'status', 'created_at')
    list_filter = ('status', 'category', 'publication_date')
    search_fields = ('title', 'author', 'keywords', 'abstract')
    date_hierarchy = 'publication_date'
    ordering = ('-publication_date', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Paper Details', {
            'fields': ('title', 'abstract', 'author', 'category', 'publication_date')
        }),
        ('Metadata & Files', {
            'fields': ('keywords', 'document', 'source_url')
        }),
        ('Publication Status', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )
