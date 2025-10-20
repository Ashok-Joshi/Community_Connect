from django.contrib import admin
from .models import Volunteer, Project, ProjectApplication


@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'location', 'created_at']
    list_filter = ['location', 'created_at']
    search_fields = ['user__first_name',
                     'user__last_name', 'user__email', 'skills']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'organizer_name', 'location',
                    'project_type', 'is_active', 'created_at']
    list_filter = ['project_type', 'location', 'is_active', 'created_at']
    search_fields = ['title', 'description', 'organizer_name']
    list_editable = ['is_active']


@admin.register(ProjectApplication)
class ProjectApplicationAdmin(admin.ModelAdmin):
    list_display = ['volunteer', 'project', 'status', 'application_date']
    list_filter = ['status', 'application_date']
    search_fields = ['volunteer__user__first_name',
                     'volunteer__user__last_name', 'project__title']
    list_editable = ['status']
