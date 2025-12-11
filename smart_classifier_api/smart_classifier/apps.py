# smart_classifier/apps.py

from django.apps import AppConfig
from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

class SmartClassifierConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'smart_classifier'
    
    # 1. Define a global variable to hold the model pipeline
    classifier_pipeline = None

    def ready(self):
        """
        This method runs once when Django starts up.
        It's the perfect place to load the expensive model.
        """
        if not self.classifier_pipeline:
            try:
                # Using a small, fast sentiment analysis model for quick testing
                model_name = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
                logger.info(f"Loading transformer model: {model_name}...")
                
                # Use the Hugging Face pipeline
                self.classifier_pipeline = pipeline(
                    "sentiment-analysis", 
                    model=model_name
                )
                logger.info("Transformer model loaded successfully!")

            except Exception as e:
                logger.error(f"Error loading model: {e}")
                # Log the error but allow the server to run (requests will fail gracefully)
