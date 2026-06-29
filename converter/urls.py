# converter/urls.py
from django.urls import path
from .views import upload_image

urlpatterns = [
    # Jab koi main website (http://127.0.0.1:8000/) khole,
    # toh 'upload_image' view chalao
    path('', upload_image, name='upload'),
]