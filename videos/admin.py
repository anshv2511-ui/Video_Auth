from django.contrib import admin
from .models import Video


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'status', 'file_size', 'uploaded_at']
    list_filter = ['status', 'uploaded_at', 'user']
    search_fields = ['title', 'description', 'user__username', 'sha256_hash']
    readonly_fields = ['sha256_hash', 'file_size', 'uploaded_at']
    
    fieldsets = (
        ('Video Information', {
            'fields': ('title', 'description', 'video_file', 'user')
        }),
        ('System Information', {
            'fields': ('sha256_hash', 'status', 'file_size', 'uploaded_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # Editing an existing object
            return self.readonly_fields + ('video_file', 'user')
        return self.readonly_fields