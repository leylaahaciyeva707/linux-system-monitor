from __future__ import annotations

import os
import shutil
import time
from pathlib import Path


def read_cpu_times(proc_stat: str = "/proc/stat") -> tuple[int, int]:
    """Return aggregate CPU time and idle time from a Linux proc-stat file."""
    with open(proc_stat, encoding="utf-8") as handle:
        fields = handle.readline().split()
    if not fields or fields[0] != "cpu":
        raise ValueError("invalid /proc/stat CPU line")
    values = [int(value) for value in fields[1:]]
    if len(values) < 4:
        raise ValueError("incomplete /proc/stat CPU counters")
    idle = values[3] + (values[4] if len(values) > 4 else 0)
    return sum(values), idle


def cpu_percent(interval: float = 0.25, proc_stat: str = "/proc/stat") -> float:
    if not 0 < interval <= 10:
        raise ValueError("interval must be greater than 0 and no more than 10 seconds")
    total1, idle1 = read_cpu_times(proc_stat)
    time.sleep(interval)
    total2, idle2 = read_cpu_times(proc_stat)
    total_delta, idle_delta = total2 - total1, idle2 - idle1
    if total_delta <= 0:
        return 0.0
    return round(100 * (1 - idle_delta / total_delta), 2)


def memory_info(meminfo: str = "/proc/meminfo") -> dict:
    values = {}
    with open(meminfo, encoding="utf-8") as handle:
        for line in handle:
            key, raw = line.split(":", 1)
            parts = raw.strip().split()
            if parts and parts[0].isdigit():
                values[key] = int(parts[0]) * (1024 if len(parts) > 1 and parts[1] == "kB" else 1)
    total = values.get("MemTotal", 0)
    available = values.get("MemAvailable", values.get("MemFree", 0))
    return {
        "total_bytes": total,
        "available_bytes": available,
        "used_percent": round(100 * (total - available) / total, 2) if total else 0.0,
    }


def disk_info(path: str = "/") -> dict:
    usage = shutil.disk_usage(path)
    return {
        "path": str(Path(path).resolve()),
        "total_bytes": usage.total,
        "used_bytes": usage.used,
        "free_bytes": usage.free,
        "used_percent": round(100 * usage.used / usage.total, 2) if usage.total else 0.0,
    }


def snapshot(path: str = "/", interval: float = 0.25) -> dict:
    if os.name != "posix" or not Path("/proc/stat").exists():
        raise OSError("Linux /proc metrics are not available on this operating system")
    return {"cpu_percent": cpu_percent(interval), "memory": memory_info(), "disk": disk_info(path)}
