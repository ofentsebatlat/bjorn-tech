from PIL import Image
from io import BytesIO
from django.core.files.uploadedfile import InMemoryUploadedFile
import sys

def resize_image(image_field, max_width=800, max_height=800, quality=85):
    """
    Resize and optimize an image while maintaining aspect ratio.
    Returns the resized image as an InMemoryUploadedFile.
    """
    img = Image.open(image_field)
    
    # Convert to RGB if image is in RGBA mode
    if img.mode in ('RGBA', 'P'):
        img = img.convert('RGB')
    
    # Get original dimensions
    width, height = img.size
    
    # Check if resizing is needed
    if width <= max_width and height <= max_height:
        return image_field
    
    # Calculate new dimensions while maintaining aspect ratio
    if width > height:
        new_width = max_width
        new_height = int(height * (max_width / width))
    else:
        new_height = max_height
        new_width = int(width * (max_height / height))
    
    # Resize the image
    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    # Save the image to a BytesIO buffer
    output = BytesIO()
    img.save(output, format='JPEG', quality=quality, optimize=True)
    output.seek(0)
    
    # Create a new InMemoryUploadedFile
    return InMemoryUploadedFile(
        output,
        'ImageField',
        f"{image_field.name.split('.')[0]}.jpg",
        'image/jpeg',
        sys.getsizeof(output),
        None
    )
