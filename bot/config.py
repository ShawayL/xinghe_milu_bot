from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
import tomllib


KNOWN_COMMANDS = (
    "start",
    "help",
    "calc",
    "text2img",
    "screenshot",
    "machinestate",
)


@dataclass(frozen=True)
class Settings:
    bot_token: str
    enabled_commands: frozenset[str]


def _read_settings_from_toml(config_path: Path) -> Settings:
    if not config_path.exists():
        raise FileNotFoundError(
            f"Config file not found: {config_path}. Copy config/config.example.toml to config/config.toml first."
        )

    with config_path.open("rb") as file:
        data = tomllib.load(file)

    token = str(data.get("telegram", {}).get("bot_token", "")).strip()
    if not token:
        raise ValueError(f"bot_token is empty in {config_path}")

    command_flags = data.get("commands", {})
    enabled_commands: set[str] = set()
    for command_name in KNOWN_COMMANDS:
        enabled = command_flags.get(command_name, True)
        if not isinstance(enabled, bool):
            raise ValueError(f"commands.{command_name} must be true/false in {config_path}")
        if enabled:
            enabled_commands.add(command_name)

    return Settings(bot_token=token, enabled_commands=frozenset(enabled_commands))


def load_settings() -> Settings:
    project_root = Path(__file__).resolve().parent.parent
    config_path = project_root / "config" / "config.toml"
    settings = _read_settings_from_toml(config_path)

    env_token = os.getenv("BOT_TOKEN", "").strip()
    if env_token:
        return Settings(bot_token=env_token, enabled_commands=settings.enabled_commands)

    return settings
