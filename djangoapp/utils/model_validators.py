from django.core.exceptions import ValidationError

def validate_png(image):
    """
    Raise a validation error when the uploaded file is not a PNG.

    Args:
        image: The uploaded image file.
    """
    if not image.name.lower().endswith('.png'):
        raise ValidationError("Apenas arquivos do tipo PNG são permitidos.")