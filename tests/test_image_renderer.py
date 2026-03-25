from io import BytesIO

import pytest
from PIL import Image

from bot.services.image_renderer import text_to_image_bytes


def test_text_to_image_bytes_success() -> None:
    output = text_to_image_bytes("hello telegram")
    assert isinstance(output, BytesIO)
    image = Image.open(output)
    assert image.format == "PNG"
    assert image.width >= 400
    assert image.height >= 220


def test_text_to_image_bytes_empty_text() -> None:
    with pytest.raises(ValueError):
        text_to_image_bytes("   ")
