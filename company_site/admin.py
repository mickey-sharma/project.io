"""
Django admin configuration for Texvo Solutions website.
All models are registered with custom admin interfaces for better UX.
"""

from django.contrib import admin
from django.utils.html import format_html
from .models import (
    HeroSection, Service, AboutSection, WhyChooseUs,
    Technology, Testimonial, ContactSubmission, CompanyInfo
)


@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    """Admin interface for Hero Section."""
    list_display = ['headline', 'is_active', 'updated_at']
    list_filter = ['is_active', 'updated_at']
    search_fields = ['headline', 'subheadline']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Content', {
            'fields': ('headline', 'subheadline')
        }),
        ('Call to Action Buttons', {
            'fields': ('cta_primary_text', 'cta_secondary_text')
        }),
        ('Visual', {
            'fields': ('background_image',)
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    """Admin interface for Services."""
    list_display = ['title', 'icon_name', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['order', 'is_active']
    ordering = ['order', 'title']

    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'icon_name', 'description')
        }),
        ('Features', {
            'fields': ('features',),
            'description': 'Enter features as a JSON list, e.g., ["Feature 1", "Feature 2", "Feature 3"]'
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
    )


@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    """Admin interface for About Section."""
    list_display = ['__str__', 'years_experience', 'projects_completed', 'is_active', 'updated_at']
    list_filter = ['is_active', 'updated_at']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Company Information', {
            'fields': ('overview', 'mission_statement')
        }),
        ('Statistics', {
            'fields': ('years_experience', 'projects_completed')
        }),
        ('Visual', {
            'fields': ('team_image',)
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(WhyChooseUs)
class WhyChooseUsAdmin(admin.ModelAdmin):
    """Admin interface for Why Choose Us points."""
    list_display = ['title', 'icon_name', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['order', 'is_active']
    ordering = ['order', 'title']

    fieldsets = (
        ('Content', {
            'fields': ('title', 'description', 'icon_name')
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
    )


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    """Admin interface for Technologies."""
    list_display = ['name', 'category', 'logo_preview', 'order', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['name']
    list_editable = ['order', 'is_active']
    ordering = ['category', 'order', 'name']

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'category', 'logo')
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
    )

    def logo_preview(self, obj):
        """Display thumbnail preview of technology logo."""
        if obj.logo:
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 100px;" />',
                obj.logo.url
            )
        return "No logo"
    logo_preview.short_description = 'Logo Preview'


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    """Admin interface for Testimonials."""
    list_display = ['client_name', 'company', 'project_type', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'project_type', 'created_at']
    search_fields = ['client_name', 'company', 'quote']
    list_editable = ['order', 'is_active']
    ordering = ['order', '-created_at']

    fieldsets = (
        ('Client Information', {
            'fields': ('client_name', 'company', 'project_type', 'avatar')
        }),
        ('Testimonial', {
            'fields': ('quote',)
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
    )


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    """Admin interface for Contact Submissions."""
    list_display = ['full_name', 'email', 'service_interest', 'is_read', 'submitted_at']
    list_filter = ['is_read', 'service_interest', 'submitted_at']
    search_fields = ['full_name', 'email', 'message']
    readonly_fields = ['full_name', 'email', 'phone', 'service_interest', 'message', 'submitted_at']
    list_editable = ['is_read']
    ordering = ['-submitted_at']
    date_hierarchy = 'submitted_at'

    fieldsets = (
        ('Contact Information', {
            'fields': ('full_name', 'email', 'phone')
        }),
        ('Inquiry Details', {
            'fields': ('service_interest', 'message')
        }),
        ('Metadata', {
            'fields': ('submitted_at', 'is_read')
        }),
    )

    def has_add_permission(self, request):
        """Prevent manual creation of contact submissions."""
        return False


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    """Admin interface for Company Information."""
    list_display = ['email', 'phone', 'updated_at']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Contact Information', {
            'fields': ('email', 'phone', 'address')
        }),
        ('Social Media', {
            'fields': ('linkedin_url', 'twitter_url', 'github_url')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def has_add_permission(self, request):
        """Only allow one company info entry."""
        return not CompanyInfo.objects.exists()

    def has_delete_permission(self, request, obj=None):
        """Prevent deletion of company info."""
        return False
