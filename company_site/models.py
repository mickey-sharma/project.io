"""
Database models for Texvo Solutions company website.
All content is managed through Django admin.
"""

from django.db import models
from django.core.validators import EmailValidator


class HeroSection(models.Model):
    """Main hero section content - only one should be active at a time."""
    headline = models.CharField(
        max_length=200,
        help_text="Main headline displayed in hero section"
    )
    subheadline = models.TextField(
        help_text="Supporting text below the headline"
    )
    cta_primary_text = models.CharField(
        max_length=50,
        default="Get Started",
        help_text="Text for primary CTA button"
    )
    cta_secondary_text = models.CharField(
        max_length=50,
        default="View Services",
        help_text="Text for secondary CTA button"
    )
    background_image = models.ImageField(
        upload_to='hero/',
        blank=True,
        null=True,
        help_text="Optional background image for hero section"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Only one hero section should be active"
    )
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Sections"
        ordering = ['-updated_at']

    def __str__(self):
        return f"Hero: {self.headline[:50]}"

    def save(self, *args, **kwargs):
        """Ensure only one hero section is active at a time."""
        if self.is_active:
            HeroSection.objects.filter(is_active=True).exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)


class Service(models.Model):
    """Services offered by Texvo Solutions."""
    title = models.CharField(
        max_length=100,
        help_text="Service name (e.g., 'Education Services')"
    )
    icon_name = models.CharField(
        max_length=50,
        help_text="Icon identifier (e.g., 'book', 'code', 'smartphone')"
    )
    description = models.TextField(
        help_text="Brief description of the service"
    )
    features = models.JSONField(
        default=list,
        help_text="List of feature points for this service"
    )
    order = models.IntegerField(
        default=0,
        help_text="Display order (lower numbers appear first)"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Whether to display this service"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class AboutSection(models.Model):
    """About company section content - only one should be active."""
    overview = models.TextField(
        help_text="Company overview text"
    )
    mission_statement = models.TextField(
        help_text="Company mission statement"
    )
    years_experience = models.IntegerField(
        default=0,
        help_text="Years of experience in the industry"
    )
    projects_completed = models.IntegerField(
        default=0,
        help_text="Total number of projects completed"
    )
    team_image = models.ImageField(
        upload_to='about/',
        blank=True,
        null=True,
        help_text="Team photo or illustration"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Only one about section should be active"
    )
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "About Section"
        verbose_name_plural = "About Sections"
        ordering = ['-updated_at']

    def __str__(self):
        return f"About Section (Updated: {self.updated_at.strftime('%Y-%m-%d')})"

    def save(self, *args, **kwargs):
        """Ensure only one about section is active at a time."""
        if self.is_active:
            AboutSection.objects.filter(is_active=True).exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)


class WhyChooseUs(models.Model):
    """Reasons why clients should choose Texvo Solutions."""
    title = models.CharField(
        max_length=100,
        help_text="Benefit title (e.g., 'Personalized Approach')"
    )
    description = models.TextField(
        help_text="Description of this benefit"
    )
    icon_name = models.CharField(
        max_length=50,
        help_text="Icon identifier for this benefit"
    )
    order = models.IntegerField(
        default=0,
        help_text="Display order (lower numbers appear first)"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Whether to display this point"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Why Choose Us Point"
        verbose_name_plural = "Why Choose Us Points"
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class Technology(models.Model):
    """Technologies and tools used by Texvo Solutions."""
    CATEGORY_CHOICES = [
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('mobile', 'Mobile'),
        ('database', 'Database'),
        ('cloud', 'Cloud/DevOps'),
        ('other', 'Other'),
    ]

    name = models.CharField(
        max_length=100,
        help_text="Technology name (e.g., 'Django', 'React')"
    )
    logo = models.ImageField(
        upload_to='tech_logos/',
        help_text="Technology logo image"
    )
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='other',
        help_text="Category of this technology"
    )
    order = models.IntegerField(
        default=0,
        help_text="Display order within category"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Whether to display this technology"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Technology"
        verbose_name_plural = "Technologies"
        ordering = ['category', 'order', 'name']

    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"


class Testimonial(models.Model):
    """Client testimonials and case studies."""
    client_name = models.CharField(
        max_length=100,
        help_text="Client's full name"
    )
    company = models.CharField(
        max_length=100,
        help_text="Client's company name"
    )
    project_type = models.CharField(
        max_length=100,
        help_text="Type of project (e.g., 'Web Application', 'Mobile App')"
    )
    quote = models.TextField(
        help_text="Client testimonial quote"
    )
    avatar = models.ImageField(
        upload_to='testimonials/',
        blank=True,
        null=True,
        help_text="Client photo/avatar (optional)"
    )
    order = models.IntegerField(
        default=0,
        help_text="Display order in testimonials slider"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Whether to display this testimonial"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"{self.client_name} - {self.company}"


class ContactSubmission(models.Model):
    """Contact form submissions from website visitors."""
    SERVICE_CHOICES = [
        ('education', 'Education Services'),
        ('web_app', 'Web Application'),
        ('mobile_app', 'Mobile Development'),
        ('general', 'General Inquiry'),
    ]

    full_name = models.CharField(
        max_length=100,
        help_text="Contact person's full name"
    )
    email = models.EmailField(
        validators=[EmailValidator()],
        help_text="Contact email address"
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        help_text="Contact phone number (optional)"
    )
    service_interest = models.CharField(
        max_length=50,
        choices=SERVICE_CHOICES,
        help_text="Type of service interested in"
    )
    message = models.TextField(
        help_text="Inquiry message"
    )
    submitted_at = models.DateTimeField(
        auto_now_add=True,
        help_text="When the form was submitted"
    )
    is_read = models.BooleanField(
        default=False,
        help_text="Mark as read after reviewing"
    )

    class Meta:
        verbose_name = "Contact Submission"
        verbose_name_plural = "Contact Submissions"
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.full_name} - {self.get_service_interest_display()} ({self.submitted_at.strftime('%Y-%m-%d')})"


class CompanyInfo(models.Model):
    """Company contact information and social media links."""
    email = models.EmailField(
        help_text="Company contact email"
    )
    phone = models.CharField(
        max_length=20,
        help_text="Company phone number"
    )
    address = models.TextField(
        help_text="Company physical address"
    )
    linkedin_url = models.URLField(
        blank=True,
        help_text="LinkedIn profile URL (optional)"
    )
    twitter_url = models.URLField(
        blank=True,
        help_text="Twitter/X profile URL (optional)"
    )
    github_url = models.URLField(
        blank=True,
        help_text="GitHub organization URL (optional)"
    )
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Company Information"
        verbose_name_plural = "Company Information"
        ordering = ['-updated_at']

    def __str__(self):
        return f"Company Info (Updated: {self.updated_at.strftime('%Y-%m-%d')})"

    def save(self, *args, **kwargs):
        """Ensure only one company info entry exists."""
        if not self.pk and CompanyInfo.objects.exists():
            # Update existing entry instead of creating new one
            existing = CompanyInfo.objects.first()
            self.pk = existing.pk
        super().save(*args, **kwargs)
