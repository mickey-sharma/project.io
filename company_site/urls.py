"""
URL configuration for company_site app.
"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
]
