from django.contrib import admin
from .models import AcademicResource, Bookmark

@admin.register(AcademicResource)
class AcademicResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'resource_type', 'source', 'created_at')
    list_filter = ('resource_type', 'source', 'created_at')
    search_fields = ('title', 'summary', 'source')
    ordering = ('-created_at',)

@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ('user', 'resource', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'resource__title')
    ordering = ('-created_at',)
