from bot.services.system_status import (
    _format_bytes,
    _format_duration,
    build_system_status_report,
)


def test_format_bytes() -> None:
    assert _format_bytes(1024) == "1.00 KB"
    assert _format_bytes(1024 * 1024) == "1.00 MB"


def test_format_duration() -> None:
    assert _format_duration(3661) == "0天 1小时 1分钟 1秒"


def test_build_system_status_report_contains_sections() -> None:
    report = build_system_status_report()
    assert "当前主机运行状态" in report
    assert "【系统信息】" in report
    assert "【CPU】" in report
    assert "【内存】" in report
    assert "【磁盘】" in report
    assert "【网络累计】" in report
    assert "【机器人进程】" in report
