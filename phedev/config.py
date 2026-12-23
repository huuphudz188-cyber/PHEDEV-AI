"""Configuration: defaults < data/config.json < PHEDEV_* environment variables."""
from __future__ import annotations

import json
import os
import sys
from dataclasses import asdict, dataclass, fields
from pathlib import Path


def home() -> Path:
    env = os.environ.get("PHEDEV_HOME")
    return Path(env).resolve() if env else Path(__file__).resolve().parents[1]


def platform_name() -> str:
    if "com.termux" in os.environ.get("PREFIX", ""):
        return "termux"
    return "windows" if sys.platform == "win32" else "linux"


@dataclass
class Config:
    host: str = "127.0.0.1"
    port: int = 11500
    api_key: str = ""
    llama_server: str = ""          # path to llama-server; empty = search PATH
    default_model: str = ""
    context: int = 0                # 0 = choose from RAM
    batch: int = 0                  # 0 = choose from platform
    threads: int = 0
    parallel: int = 1
    gpu_layers: int = -1            # -1 = try GPU then fall back to CPU
    load_timeout: int = 180
    request_timeout: int = 600
    queue_timeout: int = 60
    max_tokens: int = 1024
    workspace: str = ""
    allow_outside: int = 1          # 1 = đọc được ngoài workspace (chỉ khi host là local)
    jadx: str = ""
    max_agent_steps: int = 12
    exec_timeout: int = 120


def config_path() -> Path:
    return home() / "data" / "config.json"


def load() -> Config:
    values: dict = {}
    path = config_path()
    if path.is_file():
        values.update(json.loads(path.read_text("utf-8")))
    for f in fields(Config):
        raw = os.environ.get("PHEDEV_" + f.name.upper())
        if raw is not None:
            values[f.name] = raw
    cfg = Config()
    for f in fields(Config):
        if f.name in values:
            kind = type(getattr(cfg, f.name))
            setattr(cfg, f.name, kind(values[f.name]))
    return cfg


def save(key: str, value: str) -> None:
    default = Config()
    if key not in asdict(default):
        raise KeyError(f"Unknown setting: {key}")
    kind = type(getattr(default, key))
    path = config_path()
    data = json.loads(path.read_text("utf-8")) if path.is_file() else {}
    data[key] = kind(value)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), "utf-8")
