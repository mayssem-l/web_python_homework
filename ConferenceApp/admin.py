from django.contrib import admin
from .models import Conference
# Register your models here.
#admin.site.register(Conference)
from OrganizingCommitteeApp.models import OrganizingCommittee
from SubmissionApp.models import Submission
class SubmissionInline(admin.StackedInline):
    model = Submission
    extra = 1
    readonly_fields = ('submission_id', 'created_at', 'updated_at')
class OrganizingCommitteeInline(admin.TabularInline):
    model = OrganizingCommittee
    extra = 1
    readonly_fields = ('id', 'created_at', 'updated_at')
@admin.register(Conference)
class ConferenceAdmin(admin.ModelAdmin):
    list_display =('name', 'theme', 'start_date', 'end_date', 'location', 'created_at', 'updated_at','duration')
    ordering = ('-created_at',)
    list_filter = ('theme',)
    search_fields = ('location',)
    date_hierarchy = 'start_date'
    fieldsets =(
        ('Informations Générales', {
            'fields': ('conference_id','name', 'theme', 'description')
        }),
        ('Logistics info', {
            'fields': ('location', 'start_date', 'end_date')
        }),
    )
    readonly_fields = ('conference_id',)
    def duration(self, obj):
        if obj.start_date and obj.end_date:
            return (obj.end_date - obj.start_date).days + 1
        return "RAS"
    duration.short_description = 'Conference Duration (days)'
    inlines= [SubmissionInline, OrganizingCommitteeInline]