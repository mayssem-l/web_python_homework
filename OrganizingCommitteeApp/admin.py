from django.contrib import admin
from .models import OrganizingCommittee
# Register your models here.
#admin.site.register(OrganizingCommittee)  # Register your OrganizingCommittee model here
@admin.register(OrganizingCommittee)
class OrganizingCommitteeAdmin(admin.ModelAdmin):
    list_display = ('id', 'committee_role', 'user', 'conference', 'date_joined', 'created_at', 'updated_at')
    ordering = ('date_joined',)
    list_filter = ('committee_role', 'conference')
    search_fields = ('user__username', 'conference__name', 'committee_role')
    date_hierarchy = 'date_joined'
    fieldsets = (
        ('Committee Details', {
            'fields': ('committee_role', 'date_joined')
        }),
        ('Relations', {
            'fields': ('user', 'conference')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
