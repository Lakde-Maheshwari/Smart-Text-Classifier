

from django.urls import path
from .views import ClassifyTextView,home_view

urlpatterns = [
    path('',home_view,name='home'),
    # API endpoint at: /api/classify/
    path('classify/', ClassifyTextView.as_view(), name='classify-text'),
]