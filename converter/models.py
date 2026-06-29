# converter/models.py
from django.db import models

class ImageModel(models.Model):
    original_image = models.ImageField(upload_to='images/original/')
    processed_image = models.ImageField(upload_to='images/processed/', null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image ID: {self.id}"