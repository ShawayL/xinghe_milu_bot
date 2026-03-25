from __future__ import annotations

from datetime import datetime, timezone
import os
import platform
import socket

import psutil


def _format_bytes(num_bytes: float) -> str:
    units = ["B", "KB", "MB", "GB", "TB", "PB"]
    size = float(num_bytes)
    for unit in units:
        if size < 1024 or unit == units[-1]:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} PB"


def _format_duration(seconds: float) -> str:
    total_seconds = int(seconds)
    days, remainder = divmod(total_seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{days}天 {hours}小时 {minutes}分钟 {secs}秒"


def build_system_status_report() -> str:
    now = datetime.now(timezone.utc)

    vm = psutil.virtual_memory()
    swap = psutil.swap_memory()
    disk = psutil.disk_usage(os.getcwd())
    net = psutil.net_io_counters()

    process = psutil.Process(os.getpid())
    process_memory = process.memory_info()
    process_threads = process.num_threads()

    boot_at = datetime.fromtimestamp(psutil.boot_time(), tz=timezone.utc)
    process_start_at = datetime.fromtimestamp(process.create_time(), tz=timezone.utc)

    cpu_percent = psutil.cpu_percent(interval=0.2)
    per_cpu_percent = psutil.cpu_percent(interval=0.2, percpu=True)
    cpu_freq = psutil.cpu_freq()
    load_avg = None
    if hasattr(psutil, "getloadavg"):
        try:
            load_avg = psutil.getloadavg()
        except (OSError, AttributeError):
            load_avg = None

    lines = [
        "🖥️ 当前主机运行状态",
        f"时间(UTC): {now.strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "【系统信息】",
        f"主机名: {socket.gethostname()}",
        f"平台: {platform.platform()}",
        f"Python: {platform.python_version()} ({platform.python_implementation()})",
        f"系统启动: {boot_at.strftime('%Y-%m-%d %H:%M:%S UTC')}",
        f"系统运行时长: {_format_duration((now - boot_at).total_seconds())}",
        "",
        "【CPU】",
        f"物理核心/逻辑核心: {psutil.cpu_count(logical=False)}/{psutil.cpu_count(logical=True)}",
        f"总使用率: {cpu_percent:.1f}%",
        f"分核使用率: {', '.join(f'{v:.1f}%' for v in per_cpu_percent)}",
    ]

    if cpu_freq is not None:
        lines.append(f"当前/最大频率: {cpu_freq.current:.0f} / {cpu_freq.max:.0f} MHz")
    if load_avg is not None:
        lines.append(f"负载(1/5/15m): {load_avg[0]:.2f} / {load_avg[1]:.2f} / {load_avg[2]:.2f}")

    lines.extend(
        [
            "",
            "【内存】",
            f"内存占用: {vm.percent:.1f}%",
            f"内存已用/总量: {_format_bytes(vm.used)} / {_format_bytes(vm.total)}",
            f"内存可用: {_format_bytes(vm.available)}",
            f"Swap占用: {swap.percent:.1f}% ({_format_bytes(swap.used)} / {_format_bytes(swap.total)})",
            "",
            "【磁盘】",
            f"工作目录: {os.getcwd()}",
            f"磁盘占用: {disk.percent:.1f}%",
            f"磁盘已用/总量: {_format_bytes(disk.used)} / {_format_bytes(disk.total)}",
            "",
            "【网络累计】",
            f"发送/接收: {_format_bytes(net.bytes_sent)} / {_format_bytes(net.bytes_recv)}",
            f"数据包(发/收): {net.packets_sent} / {net.packets_recv}",
            "",
            "【机器人进程】",
            f"PID: {process.pid}",
            f"进程运行时长: {_format_duration((now - process_start_at).total_seconds())}",
            f"进程内存(RSS): {_format_bytes(process_memory.rss)}",
            f"线程数: {process_threads}",
        ]
    )

    return "\n".join(lines)
