from __future__ import annotations

from telegram import Update
from telegram.ext import ContextTypes

from bot.services.calculator import CalculationError, calculate


async def calc_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    expression = " ".join(context.args).strip()
    if not expression:
        await update.message.reply_text("用法：/calc <数学公式>，例如 /calc sin(pi/2)+sqrt(9)")
        return

    try:
        result = calculate(expression)
        await update.message.reply_text(f"结果：{result:g}")
    except CalculationError as exc:
        await update.message.reply_text(f"计算失败：{exc}")
