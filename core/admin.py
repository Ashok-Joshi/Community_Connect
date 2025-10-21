from django.contrib import admin
from django.utils import timezone
from .models import Volunteer, Project, ProjectApplication


@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'location', 'formatted_created_at']
    list_filter = ['location', 'created_at']
    search_fields = ['user__first_name',
                     'user__last_name', 'skills']

    def formatted_created_at(self, obj):
        return timezone.localtime(obj.created_at).strftime('%d %b %Y, %I:%M %p')
    formatted_created_at.short_description = 'Created At (IST)'


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'organizer_name', 'location',
                    'project_type', 'application_count', 'is_active', 'formatted_created_at']
    list_filter = ['project_type', 'location', 'is_active', 'created_at']
    search_fields = ['title', 'description', 'organizer_name']
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'formatted_created_at']

    def application_count(self, obj):
        return obj.projectapplication_set.count()
    application_count.short_description = 'Applications'

    def formatted_created_at(self, obj):
        return timezone.localtime(obj.created_at).strftime('%d %b %Y, %I:%M %p')
    formatted_created_at.short_description = 'Created At (IST)'


@admin.register(ProjectApplication)
class ProjectApplicationAdmin(admin.ModelAdmin):
    list_display = ['volunteer_name', 'volunteer_phone',
                    'project', 'status', 'formatted_application_date']
    list_filter = ['status', 'application_date', 'project__project_type']
    search_fields = ['volunteer__user__first_name',
                     'volunteer__user__last_name', 'project__title']
    list_editable = ['status']
    readonly_fields = ['application_date', 'formatted_application_date']

    fieldsets = (
        ('Application Details', {
            'fields': ('volunteer', 'project', 'status', 'formatted_application_date', 'message')
        }),
        ('Volunteer Contact Information', {
            'fields': ('volunteer_phone', 'volunteer_location')
        }),
    )

    def volunteer_name(self, obj):
        return f"{obj.volunteer.user.get_full_name() or obj.volunteer.user.username}"
    volunteer_name.short_description = 'Volunteer Name'

    def volunteer_phone(self, obj):
        return obj.volunteer.phone or "Not provided"
    volunteer_phone.short_description = 'Phone'

    def volunteer_location(self, obj):
        return obj.volunteer.location or "Not provided"
    volunteer_location.short_description = 'Location'

    def formatted_application_date(self, obj):
        return timezone.localtime(obj.application_date).strftime('%d %b %Y, %I:%M %p')
    formatted_application_date.short_description = 'Application Date (IST)'
