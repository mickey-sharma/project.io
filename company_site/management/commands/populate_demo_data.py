"""
Management command to populate demo data for Texvo Solutions website.
Run with: python manage.py populate_demo_data
"""

from django.core.management.base import BaseCommand
from company_site.models import (
    HeroSection, Service, AboutSection, WhyChooseUs,
    Technology, CompanyInfo
)


class Command(BaseCommand):
    help = 'Populates the database with demo data for Texvo Solutions website'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Starting to populate demo data...'))

        # Create Hero Section
        hero, created = HeroSection.objects.get_or_create(
            headline="Transform Your Business with Custom Technology Solutions",
            defaults={
                'subheadline': 'Texvo Solutions delivers personalized education services and cutting-edge web & mobile applications tailored to your needs',
                'cta_primary_text': 'Get Started',
                'cta_secondary_text': 'View Services',
                'is_active': True,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created Hero Section'))
        else:
            self.stdout.write(self.style.WARNING('Hero Section already exists'))

        # Create Services
        services_data = [
            {
                'title': 'Education Services',
                'icon_name': 'graduation-cap',
                'description': 'Comprehensive educational programs tailored to your learning goals',
                'features': [
                    'Custom training programs',
                    'Technical skill development',
                    'Corporate workshops',
                    'One-on-one mentoring'
                ],
                'order': 1,
            },
            {
                'title': 'Web Applications',
                'icon_name': 'code',
                'description': 'Modern, scalable web applications built with cutting-edge technologies',
                'features': [
                    'Custom Django/React web apps',
                    'E-commerce solutions',
                    'Progressive Web Apps (PWA)',
                    'API development'
                ],
                'order': 2,
            },
            {
                'title': 'Mobile Development',
                'icon_name': 'mobile',
                'description': 'Native and cross-platform mobile applications for iOS and Android',
                'features': [
                    'Native Android apps',
                    'iOS applications',
                    'Cross-platform solutions',
                    'App maintenance & support'
                ],
                'order': 3,
            },
        ]

        for service_data in services_data:
            service, created = Service.objects.get_or_create(
                title=service_data['title'],
                defaults=service_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created Service: {service.title}'))

        # Create About Section
        about, created = AboutSection.objects.get_or_create(
            defaults={
                'overview': 'At Texvo Solutions Pvt Ltd, we bridge the gap between education and technology. Our team of experienced developers and educators works closely with clients to deliver personalized solutions that drive real business results.',
                'mission_statement': 'Our mission is to empower businesses and individuals through innovative technology solutions and comprehensive education services. We believe in building long-term partnerships based on trust, quality, and excellence.',
                'years_experience': 5,
                'projects_completed': 50,
                'is_active': True,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created About Section'))

        # Create Why Choose Us points
        why_choose_data = [
            {
                'title': 'Personalized Approach',
                'description': 'We tailor every solution to your specific needs and business goals',
                'icon_name': 'user-check',
                'order': 1,
            },
            {
                'title': 'Expert Team',
                'description': 'Experienced developers and educators passionate about technology',
                'icon_name': 'users-cog',
                'order': 2,
            },
            {
                'title': 'Cutting-Edge Tech',
                'description': 'We use modern frameworks and industry best practices',
                'icon_name': 'rocket',
                'order': 3,
            },
            {
                'title': 'Ongoing Support',
                'description': 'We\'re with you every step of the way, even after launch',
                'icon_name': 'headset',
                'order': 4,
            },
        ]

        for point_data in why_choose_data:
            point, created = WhyChooseUs.objects.get_or_create(
                title=point_data['title'],
                defaults=point_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created Why Choose Us: {point.title}'))

        # Create Company Info
        company_info, created = CompanyInfo.objects.get_or_create(
            defaults={
                'email': 'contact@texvo.co.in',
                'phone': '+91 XXXXX XXXXX',
                'address': 'Your Address Here\nCity, State - PIN\nIndia',
                'linkedin_url': 'https://linkedin.com/company/texvo-solutions',
                'twitter_url': 'https://twitter.com/texvosolutions',
                'github_url': 'https://github.com/texvosolutions',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created Company Info'))

        self.stdout.write(self.style.SUCCESS('\n' + '='*50))
        self.stdout.write(self.style.SUCCESS('Demo data population completed!'))
        self.stdout.write(self.style.SUCCESS('='*50 + '\n'))
        self.stdout.write(self.style.WARNING('NOTE: Technology logos and images need to be uploaded manually through Django admin.'))
        self.stdout.write(self.style.WARNING('Visit /admin to manage all content and upload images.\n'))
