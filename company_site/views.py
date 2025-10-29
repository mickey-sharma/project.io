"""
Views for Texvo Solutions website.
"""

from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import (
    HeroSection, Service, AboutSection, WhyChooseUs,
    Technology, Testimonial, CompanyInfo
)
from .forms import ContactForm


def homepage(request):
    """
    Main homepage view - renders single-page website with all sections.
    All content is loaded from database models.
    """
    # Handle contact form submission
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Save the submission
            submission = form.save()

            # Send notification email (if configured)
            try:
                send_mail(
                    subject=f'New Contact Form Submission from {submission.full_name}',
                    message=f"""
                    New contact form submission received:

                    Name: {submission.full_name}
                    Email: {submission.email}
                    Phone: {submission.phone or 'Not provided'}
                    Service Interest: {submission.get_service_interest_display()}

                    Message:
                    {submission.message}

                    Submitted at: {submission.submitted_at.strftime('%Y-%m-%d %H:%M:%S')}
                    """,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.EMAIL_HOST_USER or 'contact@texvo.co.in'],
                    fail_silently=True,
                )
            except Exception as e:
                # Log error but don't fail the request
                print(f"Email sending failed: {e}")

            messages.success(
                request,
                'Thank you for your message! We will get back to you shortly.'
            )
            return redirect('homepage')
        else:
            messages.error(
                request,
                'Please correct the errors in the form below.'
            )
    else:
        form = ContactForm()

    # Fetch all content from database
    context = {
        'hero': HeroSection.objects.filter(is_active=True).first(),
        'services': Service.objects.filter(is_active=True),
        'about': AboutSection.objects.filter(is_active=True).first(),
        'why_choose_us': WhyChooseUs.objects.filter(is_active=True),
        'technologies': Technology.objects.filter(is_active=True),
        'testimonials': Testimonial.objects.filter(is_active=True),
        'company_info': CompanyInfo.objects.first(),
        'contact_form': form,
    }

    return render(request, 'company_site/index.html', context)
