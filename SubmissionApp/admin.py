from django.contrib import admin
from .models import Submission
from django.utils import timezone
# Register your models here.
#admin.site.register(Submission)  # Register your Submission model here
@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('submission_id', 'title', 'status', 'conference', 'payed', 'created_at', 'updated_at')
    ordering =('sumbission_date',)
    list_filter = ('status', 'payed', 'conference')
    search_fields = ('title', 'submission_id', 'user__username', 'conference__name')
    date_hierarchy = 'sumbission_date'
    fieldsets = (
        ('Détails de la Soumission', {
            'fields': ('submission_id', 'title', 'abstract', 'keywords', 'paper', 'status', 'payed')
        }),
        ('Relations', {
            'fields': ('user', 'conference')
        }),
        ('Dates Importantes', {
            'fields': ('sumbission_date', 'created_at', 'updated_at')
        }),
    )
    readonly_fields = ('submission_id', 'sumbission_date', 'created_at', 'updated_at')
    

