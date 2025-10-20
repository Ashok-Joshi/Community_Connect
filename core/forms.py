from django import forms
from .models import Volunteer


class VolunteerRegistrationForm(forms.ModelForm):
    class Meta:
        model = Volunteer
        fields = ['phone', 'skills', 'interests', 'location', 'availability']
        widgets = {
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your phone number'
            }),
            'skills': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'List your skills separated by commas',
                'rows': 3
            }),
            'interests': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'List your interests separated by commas',
                'rows': 3
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your city or area'
            }),
            'availability': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Weekends, Evenings, etc.'
            }),
        }
