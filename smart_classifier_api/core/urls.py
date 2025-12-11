# core/urls.py (or config/urls.py)

from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include the API endpoints under a base path like 'api/'
    path('api/', include('smart_classifier.urls')), 
]