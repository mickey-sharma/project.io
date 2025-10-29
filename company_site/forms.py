"""
Forms for Texvo Solutions website.
"""

from django import forms
from .models import ContactSubmission


class ContactForm(forms.ModelForm):
    """Contact form for website visitors."""

    class Meta:
        model = ContactSubmission
        fields = ['full_name', 'email', 'phone', 'service_interest', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 rounded-lg border border-gray-300 focus:border-cyan-500 focus:ring-2 focus:ring-cyan-200 outline-none transition-all',
                'placeholder': 'Your Full Name',
                'required': True,
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full px-4 py-3 rounded-lg border border-gray-300 focus:border-cyan-500 focus:ring-2 focus:ring-cyan-200 outline-none transition-all',
                'placeholder': 'your.email@example.com',
                'required': True,
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 rounded-lg border border-gray-300 focus:border-cyan-500 focus:ring-2 focus:ring-cyan-200 outline-none transition-all',
                'placeholder': '+91 XXXXX XXXXX (Optional)',
            }),
            'service_interest': forms.Select(attrs={
                'class': 'w-full px-4 py-3 rounded-lg border border-gray-300 focus:border-cyan-500 focus:ring-2 focus:ring-cyan-200 outline-none transition-all',
                'required': True,
            }),
            'message': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 rounded-lg border border-gray-300 focus:border-cyan-500 focus:ring-2 focus:ring-cyan-200 outline-none transition-all',
                'placeholder': 'Tell us about your project or inquiry...',
                'rows': 5,
                'required': True,
            }),
        }
        labels = {
            'full_name': 'Full Name',
            'email': 'Email Address',
            'phone': 'Phone Number',
            'service_interest': 'Service Interest',
            'message': 'Message',
        }

    def clean_email(self):
        """Validate email address."""
        email = self.cleaned_data.get('email')
        if email:
            email = email.lower().strip()
        return email

    def clean_full_name(self):
        """Validate and clean full name."""
        full_name = self.cleaned_data.get('full_name')
        if full_name:
            full_name = full_name.strip()
            if len(full_name) < 2:
                raise forms.ValidationError("Please enter your full name.")
        return full_name

    def clean_message(self):
        """Validate message length."""
        message = self.cleaned_data.get('message')
        if message:
            message = message.strip()
            if len(message) < 10:
                raise forms.ValidationError("Please provide more details (at least 10 characters).")
        return message
