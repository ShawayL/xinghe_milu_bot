from io import BytesIO

import pytest
from PIL import Image

from bot.services import screenshot_capture


def test_capture_screenshot_png_success(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_grab(all_screens: bool = True) -> Image.Image:
        return Image.new("RGB", (100, 80), "white")

    monkeypatch.setattr(screenshot_capture.ImageGrab, "grab", fake_grab)

    output = screenshot_capture.capture_screenshot_png()
    assert isinstance(output, BytesIO)
    image = Image.open(output)
    assert image.format == "PNG"
    assert image.size == (100, 80)


def test_capture_screenshot_png_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_grab(all_screens: bool = True) -> Image.Image:
        raise OSError("screen backend unavailable")

    monkeypatch.setattr(screenshot_capture.ImageGrab, "grab", fake_grab)

    with pytest.raises(RuntimeError, match="截图失败"):
        screenshot_capture.capture_screenshot_png()
