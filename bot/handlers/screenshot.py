from __future__ import annotations

from telegram import InputFile, Update
from telegram.ext import ContextTypes

from bot.services.screenshot_capture import capture_screenshot_png


async def screenshot_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        image_io = capture_screenshot_png()
    except RuntimeError as exc:
        await update.message.reply_text(str(exc))
        return

    await update.message.reply_photo(
        photo=InputFile(image_io, filename="screenshot.png"),
        caption="当前电脑截图",
    )
