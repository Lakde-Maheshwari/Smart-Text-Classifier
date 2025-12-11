# smart_classifier/views.py - UPDATED LOGIC

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import logging

from .serializers import TextClassificationSerializer
# Import the AppConfig class where the model is stored
from .apps import SmartClassifierConfig 
from django.conf import settings
logger = logging.getLogger(__name__)
from django.shortcuts import render

def home_view(request):
    """Simple view to serve the documentation/test page."""
    # This function just renders the HTML template.
    return render(request, 'home.html', {})

class ClassifyTextView(APIView):
    """
    API View for receiving text and returning a classification using a transformer model.
    """
    def post(self, request, format=None):
        serializer = TextClassificationSerializer(data=request.data)
        
        if serializer.is_valid():
            input_text = serializer.validated_data['text']
            
            # 1. Get the globally loaded model pipeline
            model = getattr(settings, 'CLASSIFIER_PIPELINE', None)
            
            if model is None:
                # This ensures the API doesn't crash if the model load failed
                return Response(
                    {"error": "Model not loaded. Server may still be starting or failed to load model."}, 
                    status=status.HTTP_503_SERVICE_UNAVAILABLE
                )
            
            try:
                # 2. RUN MODEL INFERENCE (The NLP part)
                # The pipeline returns a list of dictionaries: [{'label': 'POSITIVE', 'score': 0.9998}]
                results = model(input_text)
                
                # 3. Format the Real Response
                response_data = {
                    "input_text": input_text,
                    "prediction": results[0]['label'],
                    "score": round(float(results[0]['score']), 4), # Ensure score is a standard float
                    "model_used": "DistilBERT-SST2-Sentiment"
                }
                print(response_data)
                return Response(response_data, status=status.HTTP_200_OK)
            
            except Exception as e:
                logger.error(f"Inference Error: {e}")
                return Response(
                    {"error": "An error occurred during model inference.", "details": str(e)}, 
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)