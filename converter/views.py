# converter/views.py
from django.shortcuts import render
from .models import ImageModel
from PIL import Image  # Pillow se Image module import karein
import io # In-memory file ke liye
from django.core.files.base import ContentFile

def upload_image(request):
    context = {}
    if request.method == 'POST':
        # 1. Form se upload ki gayi file lein
        uploaded_file = request.FILES.get('image_upload')

        if uploaded_file:
            try:
                # 2. Image ko Pillow se kholein
                img = Image.open(uploaded_file)

                # 3. Image ko Black & White (Grayscale 'L' mode) mein convert karein
                bw_img = img.convert('L')

                # 4. Nayi B&W image ko memory mein (RAM mein) save karein
                buffer = io.BytesIO()
                bw_img.save(buffer, format='PNG') # format PNG rakhein

                # 5. File ka naam tayaar karein
                file_name = uploaded_file.name.split('.')[0] + '_bw.png'

                # 6. Memory se ek nayi Django file banayein
                bw_file = ContentFile(buffer.getvalue(), name=file_name)

                # 7. Database model banayein aur dono images save karein
                image_instance = ImageModel(
                    original_image=uploaded_file, # Original file
                    processed_image=bw_file      # Nayi B&W file
                )
                image_instance.save()

                # Template ko batayein ki sab safal raha
                context['image_instance'] = image_instance
                context['message'] = 'Image converted successfully!'

            except Exception as e:
                # Agar koi error aaye
                context['message'] = f'Error: {e}'

    # GET request (yaani form khulne) par ya POST ke baad, template dikhayein
    return render(request, 'converter/upload.html', context)