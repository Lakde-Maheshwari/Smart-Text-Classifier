from rest_framework import serializers

# smart_classifier/serializers.py

class TextClassificationSerializer(serializers.Serializer):
    """
    Serializer to handle the incoming text data for classification.
    """
    text = serializers.CharField(
        max_length=5000, # Set a reasonable limit for input text length
        required=True,
        help_text="The text to be classified."
    )

    # Note: We can add a read-only output field later if needed, 
    # but for now, the view will just return a dict directly.