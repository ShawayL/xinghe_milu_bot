from __future__ import annotations

from io import BytesIO
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def _pick_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    windows_fonts = [
        Path("C:/Windows/Fonts/msyh.ttc"),
        Path("C:/Windows/Fonts/simhei.ttf"),
        Path("C:/Windows/Fonts/arial.ttf"),
    ]
    for font_path in windows_fonts:
        if font_path.exists():
            return ImageFont.truetype(str(font_path), size=size)
    return ImageFont.load_default()


def text_to_image_bytes(text: str) -> BytesIO:
    clean_text = text.strip()
    if not clean_text:
        raise ValueError("文本不能为空")

    wrapped = "\n".join(textwrap.wrap(clean_text, width=24))
    font = _pick_font(size=36)
    padding = 40

    dummy_img = Image.new("RGB", (1, 1), color="white")
    draw = ImageDraw.Draw(dummy_img)
    bbox = draw.multiline_textbbox((0, 0), wrapped, font=font, spacing=12)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    width = max(400, text_width + padding * 2)
    height = max(220, text_height + padding * 2)

    image = Image.new("RGB", (width, height), color="white")
    draw = ImageDraw.Draw(image)
    draw.multiline_text(
        (padding, padding),
        wrapped,
        font=font,
        fill="black",
        spacing=12,
    )

    output = BytesIO()
    image.save(output, format="PNG")
    output.seek(0)
    return output
