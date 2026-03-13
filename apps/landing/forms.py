from django import forms
from django.core.exceptions import ValidationError
import re

from .models import ServiceRequest


class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['name', 'phone', 'problem_description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+1 (XXX) XXX-XXXX',
                'required': True
            }),
            'problem_description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe the issue with your appliance...',
                'rows': 4,
                'required': True
            }),
        }
        labels = {
            'name': 'Full Name',
            'phone': 'Phone Number',
            'problem_description': 'Problem Description',
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if len(name.strip()) < 2:
            raise ValidationError("Name must be at least 2 characters long")
        return name.strip()

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        # Remove all non-digit characters
        phone_clean = re.sub(r'\D', '', phone)

        if len(phone_clean) < 10:
            raise ValidationError("Phone number must have at least 10 digits")
        if len(phone_clean) > 15:
            raise ValidationError("Phone number is too long")

        return phone

    def clean_problem_description(self):
        description = self.cleaned_data.get('problem_description')
        if len(description.strip()) < 10:
            raise ValidationError("Please provide a more detailed description (at least 10 characters)")
        return description.strip()