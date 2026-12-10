from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase
from PIL import Image

from utils.image import resize_image
from utils.model_validators import validate_png


class ValidatePngTests(SimpleTestCase):
    def test_rejects_jpg_file(self):
        image = SimpleUploadedFile('favicon.jpg', b'not an image')

        with self.assertRaises(ValidationError):
            validate_png(image)

    def test_accepts_png_file(self):
        image = SimpleUploadedFile('favicon.png', b'not an image')

        self.assertIsNone(validate_png(image))


class ResizeImageTests(SimpleTestCase):
    def test_resizes_image_using_its_storage_path(self):
        with TemporaryDirectory() as temp_dir:
            image_path = Path(temp_dir) / 'favicon.png'
            Image.new('RGBA', (100, 50)).save(image_path)

            resize_image(SimpleNamespace(path=str(image_path)), new_width=32)

            with Image.open(image_path) as resized:
                self.assertEqual(resized.size, (32, 16))

    def test_does_not_close_or_change_image_already_within_width(self):
        with TemporaryDirectory() as temp_dir:
            image_path = Path(temp_dir) / 'favicon.png'
            Image.new('RGBA', (16, 16)).save(image_path)

            result = resize_image(
                SimpleNamespace(path=str(image_path)),
                new_width=32,
            )

            self.assertEqual(result.size, (16, 16))
            with Image.open(image_path) as original:
                self.assertEqual(original.size, (16, 16))
            result.close()
