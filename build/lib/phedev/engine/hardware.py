"""Hardware probing and conservative runtime suggestions."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys


def total_and_free_ram() -> tuple[int, int]:
    """Bytes (total, available). Returns (0, 0) when it cannot be measured."""
    try:
        if sys.platform == "win32":
            import ctypes

            class Status(ctypes.Structure):
                _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
                    (n, ctypes.c_ulonglong) for n in
                    ("total", "avail", "tp", "ap", "tv", "av", "ev")]

            s = Status()
            s.length = ctypes.sizeof(s)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s))
            return s.total, s.avail
        info = {}
        with open("/proc/meminfo", encoding="ascii") as fh:
            for line in fh:
                key, value = line.split(":", 1)
                info[key] = int(value.split()[0]) * 1024
        return info["MemTotal"], info.get("MemAvailable", info["MemFree"])
    except (OSError, KeyError, ValueError, AttributeError):
        return 0, 0


def gpu_name() -> str:
    exe = shutil.which("nvidia-smi")
    if not exe:
        return ""
    try:
        out = subprocess.run([exe, "--query-gpu=name,memory.total", "--format=csv,noheader"],
                             capture_output=True, text=True, timeout=10)
        return out.stdout.strip() if out.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def suggest(model_bytes: int = 0) -> dict:
    total, free = total_and_free_ram()
    spare_gb = max(free - model_bytes, 0) / 2**30
    context = 2048
    if spare_gb > 3:
        context = 4096
    if spare_gb > 8:
        context = 8192
    cores = os.cpu_count() or 2
    return {"context": context, "batch": 256 if spare_gb < 3 else 512,
            "threads": max(1, cores // 2 if cores > 4 else cores),
            "ram_total": total, "ram_free": free, "cores": cores, "gpu": gpu_name()}
