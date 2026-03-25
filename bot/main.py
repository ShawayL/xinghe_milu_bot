from __future__ import annotations

import asyncio
import logging
from typing import Awaitable, Callable

from telegram import BotCommand
from telegram.ext import Application, CommandHandler

from bot.config import load_settings
from bot.handlers.basic import help_handler, start_handler
from bot.handlers.calc import calc_handler
from bot.handlers.screenshot import screenshot_handler
from bot.handlers.status import status_handler
from bot.handlers.text2img import text2img_handler


HandlerFunc = Callable[[object, object], Awaitable[None]]
COMMAND_SPECS: tuple[tuple[str, str, HandlerFunc], ...] = (
    ("start", "开始使用", start_handler),
    ("help", "查看帮助", help_handler),
    ("calc", "计算公式", calc_handler),
    ("text2img", "文本转图片", text2img_handler),
    ("screenshot", "发送当前电脑截图", screenshot_handler),
    ("machinestate", "查看机器运行状态", status_handler),
)


async def _post_init(app: Application) -> None:
    menu_commands: list[BotCommand] = app.bot_data.get("menu_commands", [])
    await app.bot.set_my_commands(menu_commands)


def build_app() -> Application:
    settings = load_settings()
    app = Application.builder().token(settings.bot_token).post_init(_post_init).build()
    app.bot_data["enabled_commands"] = set(settings.enabled_commands)

    menu_commands: list[BotCommand] = []
    for command, description, handler in COMMAND_SPECS:
        if command not in settings.enabled_commands:
            continue
        app.add_handler(CommandHandler(command, handler))
        menu_commands.append(BotCommand(command, description))

    app.bot_data["menu_commands"] = menu_commands
    return app


def main() -> None:
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO,
    )
    asyncio.set_event_loop(asyncio.new_event_loop())
    app = build_app()
    app.run_polling()


if __name__ == "__main__":
    main()
