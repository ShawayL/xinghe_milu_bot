from __future__ import annotations

from telegram import Update
from telegram.ext import ContextTypes


COMMAND_HELP_LINES = {
    "calc": "/calc <数学公式> - 计算结果，例如 /calc sin(pi/2)+sqrt(9)",
    "text2img": "/text2img <文本> - 生成包含该文本的图片",
    "screenshot": "/screenshot - 发送当前电脑截图",
    "machinestate": "/machinestate - 查看当前计算机与机器人进程运行状态",
}


def _build_help_text(enabled_commands: set[str]) -> str:
    lines = [COMMAND_HELP_LINES[name] for name in COMMAND_HELP_LINES if name in enabled_commands]
    if not lines:
        return "当前未启用业务指令，请联系管理员在配置文件中开启命令。"
    indexed_lines = [f"{idx}) {line}" for idx, line in enumerate(lines, start=1)]
    return "可用指令：\n" + "\n".join(indexed_lines)


async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    enabled_commands = set(context.application.bot_data.get("enabled_commands", set()))
    help_text = _build_help_text(enabled_commands)
    await update.message.reply_text(
        "你好，我是一个工具机器人。\n"
        f"{help_text}"
    )


async def help_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    enabled_commands = set(context.application.bot_data.get("enabled_commands", set()))
    await update.message.reply_text(_build_help_text(enabled_commands))
