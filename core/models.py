from django.db import models
from django.contrib.auth.models import User


class Volunteer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True)
    skills = models.TextField(
        blank=True, help_text="List your skills separated by commas")
    interests = models.TextField(
        blank=True, help_text="List your interests separated by commas")
    location = models.CharField(max_length=100, blank=True)
    availability = models.CharField(
        max_length=100, blank=True, help_text="e.g., Weekends, Evenings, etc.")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.location}"


class Project(models.Model):
    PROJECT_TYPES = [
        ('education', 'Education'),
        ('environment', 'Environment'),
        ('health', 'Health'),
        ('community', 'Community Development'),
        ('animals', 'Animal Welfare'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    organizer_name = models.CharField(max_length=100)
    organizer_email = models.EmailField()
    location = models.CharField(max_length=100)
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPES)
    required_skills = models.TextField(
        help_text="List required skills separated by commas")
    time_commitment = models.CharField(
        max_length=100, help_text="e.g., 2 hours weekly, Full day event")
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    image = models.ImageField(
        upload_to='project_images/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ProjectApplication(models.Model):
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    application_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected')
    ], default='pending')
    message = models.TextField(blank=True)

    class Meta:
        unique_together = ['volunteer', 'project']

    def __str__(self):
        return f"{self.volunteer.user.get_full_name()} - {self.project.title}"
