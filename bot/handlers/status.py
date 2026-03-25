from __future__ import annotations

from telegram import Update
from telegram.ext import ContextTypes

from bot.services.system_status import build_system_status_report


async def status_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    report = build_system_status_report()
    await update.message.reply_text(report)
