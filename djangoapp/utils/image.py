from pathlib import Path

from PIL import Image


def resize_image(image_django, new_width=800, optimize=True, quality=60):
    image_path = Path(image_django.path)
    with Image.open(image_path) as image_pillow:
        original_width, original_height = image_pillow.size

        if original_width <= new_width:
            return image_pillow.copy()

        new_height = round(new_width * original_height / original_width)
        new_image = image_pillow.resize(
            (new_width, new_height),
            Image.Resampling.LANCZOS,
        )

    new_image.save(
        image_path,
        optimize=optimize,
        quality=quality,
    )

    return new_image