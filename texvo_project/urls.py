"""
URL configuration for Texvo Solutions website project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('company_site.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Customize admin site
admin.site.site_header = "Texvo Solutions Admin"
admin.site.site_title = "Texvo Admin Portal"
admin.site.index_title = "Welcome to Texvo Solutions Administration"
