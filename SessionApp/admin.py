from django.contrib import admin
from .models import Session
# Register your models here.*
#admin.site.register(Session)  # Register your Session model here
@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('title', 'topic', 'session_day', 'start_time', 'end_time', 'room', 'conference', 'created_at', 'updated_at')
    ordering = ('-created_at',)
    list_filter = ('session_day', 'conference')
    search_fields = ('title', 'topic', 'room')
    date_hierarchy = 'session_day'
    fieldsets = (
        ('General Info', {
            'fields': ('session_id','title', 'topic', 'room')
        }),
        ('Schedule Info', {
            'fields': ('session_day', 'start_time', 'end_time', 'conference')
        }),
    )
    readonly_fields = ('session_id','created_at', 'updated_at')

