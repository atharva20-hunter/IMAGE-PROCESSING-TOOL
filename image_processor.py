
from io import BytesIO
from PIL import Image


def resize_image(image, width, height, maintain_aspect_ratio=True):
    """
    Resize an image to the given dimensions.
    """

    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive.")

    if maintain_aspect_ratio:
        original_width, original_height = image.size
        aspect_ratio = original_width / original_height
        height = int(width / aspect_ratio)

    return image.resize(
        (width, height),
        resample=Image.Resampling.LANCZOS
    )


def crop_image(image, left, top, right, bottom):
    """
    Crop an image using the given coordinates.
    """

    if left < 0 or top < 0:
        raise ValueError("Crop coordinates cannot be negative.")

    if right > image.width or bottom > image.height:
        raise ValueError("Crop coordinates exceed image dimensions.")

    if left >= right or top >= bottom:
        raise ValueError("Invalid crop dimensions.")

    return image.crop((left, top, right, bottom))


def compress_image(image, quality=70):
    """
    Compress an image and return JPEG data.
    """

    if quality < 1 or quality > 95:
        raise ValueError("Quality must be between 1 and 95.")

    output = BytesIO()

    if image.mode != "RGB":
        image = image.convert("RGB")

    image.save(
        output,
        format="JPEG",
        quality=quality,
        optimize=True
    )

    return output.getvalue()


def convert_image(image, output_format):
    """
    Convert an image into the selected format.
    """

    supported_formats = ["JPEG", "PNG", "WEBP"]

    output_format = output_format.upper()

    if output_format not in supported_formats:
        raise ValueError("Unsupported image format.")

    output = BytesIO()

    if output_format == "JPEG":
        image = image.convert("RGB")

    elif output_format == "PNG":
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA")

    elif output_format == "WEBP":
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGB")

    image.save(
        output,
        format=output_format
    )

    return output.getvalue()
