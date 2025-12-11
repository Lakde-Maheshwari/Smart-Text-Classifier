# classifier_app/urls.py

from django.urls import path
from .views import ClassifyTextView

urlpatterns = [
    # API endpoint at: /api/classify/
    path('classify/', ClassifyTextView.as_view(), name='classify-text'),
]