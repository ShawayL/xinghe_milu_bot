from __future__ import annotations

from telegram import InputFile, Update
from telegram.ext import ContextTypes

from bot.services.image_renderer import text_to_image_bytes


async def text2img_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = " ".join(context.args).strip()
    if not text:
        await update.message.reply_text("用法：/text2img <文本内容>")
        return

    try:
        image_io = text_to_image_bytes(text)
    except ValueError as exc:
        await update.message.reply_text(f"生成失败：{exc}")
        return

    await update.message.reply_photo(
        photo=InputFile(image_io, filename="text2img.png"),
        caption="已生成图片",
    )
