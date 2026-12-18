
import unittest
from PIL import Image

from image_processor import (
    resize_image,
    crop_image,
    compress_image,
    convert_image
)


class TestImageProcessor(unittest.TestCase):

    def setUp(self):
        """
        Create a sample image for testing.
        """
        self.image = Image.new("RGB", (100, 100), color="blue")

    def test_resize_image(self):
        resized = resize_image(self.image, 50, 50, False)

        self.assertEqual(resized.size, (50, 50))

    def test_crop_image(self):
        cropped = crop_image(self.image, 10, 10, 80, 80)

        self.assertEqual(cropped.size, (70, 70))

    def test_compress_image(self):
        compressed = compress_image(self.image, 70)

        self.assertIsInstance(compressed, bytes)
        self.assertGreater(len(compressed), 0)

    def test_convert_image(self):

        for image_format in ["JPEG", "PNG", "WEBP"]:

            converted = convert_image(
                self.image,
                image_format
            )

            self.assertIsInstance(converted, bytes)
            self.assertGreater(len(converted), 0)

    def test_invalid_resize_dimensions(self):

        with self.assertRaises(ValueError):
            resize_image(self.image, 0, 50)

    def test_invalid_crop_coordinates(self):

        with self.assertRaises(ValueError):
            crop_image(self.image, 80, 80, 20, 20)

    def test_invalid_compression_quality(self):

        with self.assertRaises(ValueError):
            compress_image(self.image, 100)

    def test_invalid_conversion_format(self):

        with self.assertRaises(ValueError):
            convert_image(self.image, "GIF")


if __name__ == "__main__":
    unittest.main()
