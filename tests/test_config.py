from pathlib import Path

from bot import config


def test_read_settings_from_toml_with_command_flags(tmp_path: Path) -> None:
    cfg = tmp_path / "config.toml"
    cfg.write_text(
        """
[telegram]
bot_token = "file_token"

[commands]
start = true
help = true
calc = true
text2img = false
screenshot = true
machinestate = false
""".strip(),
        encoding="utf-8",
    )

    settings = config._read_settings_from_toml(cfg)
    assert settings.bot_token == "file_token"
    assert "calc" in settings.enabled_commands
    assert "text2img" not in settings.enabled_commands
    assert "machinestate" not in settings.enabled_commands


def test_load_settings_env_token_override(monkeypatch) -> None:
    monkeypatch.setenv("BOT_TOKEN", "env_token")

    settings = config.load_settings()
    assert settings.bot_token == "env_token"
    assert "calc" in settings.enabled_commands


def test_read_settings_invalid_command_flag_type(tmp_path: Path) -> None:
    cfg = tmp_path / "config.toml"
    cfg.write_text(
        """
[telegram]
bot_token = "file_token"

[commands]
calc = "yes"
""".strip(),
        encoding="utf-8",
    )

    try:
        config._read_settings_from_toml(cfg)
        assert False, "expected ValueError"
    except ValueError as exc:
        assert "commands.calc" in str(exc)
