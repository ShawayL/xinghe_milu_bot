from __future__ import annotations

from io import BytesIO

from PIL import ImageGrab


def capture_screenshot_png() -> BytesIO:
    try:
        image = ImageGrab.grab(all_screens=True)
    except Exception as exc:  # pragma: no cover - platform-specific runtime failures
        raise RuntimeError(f"截图失败: {exc}") from exc

    output = BytesIO()
    image.save(output, format="PNG")
    output.seek(0)
    return output
