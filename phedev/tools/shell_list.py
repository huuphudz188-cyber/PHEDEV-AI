"""Liệt kê file bằng PowerShell. Lệnh cố định, không ghép chuỗi từ người dùng hay model."""
from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

from phedev.tools.workspace import SENSITIVE_DIRS, SKIP, ProjectTools

# Thư mục cần liệt kê được truyền qua cwd, không nằm trong chuỗi lệnh.
PS_SCRIPT = (
    "$ErrorActionPreference='SilentlyContinue'; "
    "[Console]::OutputEncoding=[System.Text.Encoding]::UTF8; "
    "$root=(Get-Location).ProviderPath; "
    "Get-ChildItem -LiteralPath $root -Recurse -File -Force | "
    "ForEach-Object { $_.FullName.Substring($root.Length).TrimStart([char[]]'\\/') }"
)

SOURCE_SUFFIXES = {
    ".py", ".js", ".mjs", ".ts", ".tsx", ".jsx", ".java", ".kt", ".c", ".cpp",
    ".h", ".hpp", ".cs", ".rs", ".go", ".php", ".rb", ".swift", ".ps1", ".sh",
    ".bat", ".html", ".css", ".sql",
}


def _allowed(relative: str) -> bool:
    parts = relative.split("/")
    if any(part in SKIP or part in SENSITIVE_DIRS for part in parts[:-1]):
        return False
    return not ProjectTools._is_sensitive(Path(parts[-1]))


def _inside_out(paths: list[str]) -> list[str]:
    return sorted(paths, key=lambda p: (-p.count("/"), p.rpartition("/")[0], p))


def list_files(root: str | Path, timeout: int = 60) -> dict:
    """Trả {"command", "files", "note"}. Dùng os.walk nếu PowerShell không chạy được."""
    root = Path(root).resolve()
    executable = shutil.which("powershell") or shutil.which("pwsh")
    note = "Không tìm thấy PowerShell"

    if executable:
        try:
            done = subprocess.run(
                [executable, "-NoLogo", "-NoProfile", "-NonInteractive", "-Command", PS_SCRIPT],
                cwd=root,
                capture_output=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
                shell=False,
                stdin=subprocess.DEVNULL,
            )
            if done.returncode == 0:
                lines = (line.strip().replace(os.sep, "/") for line in done.stdout.splitlines())
                files = [line for line in lines if line and _allowed(line)]
                return {"command": PS_SCRIPT, "files": _inside_out(files), "note": ""}
            note = f"PowerShell lỗi (mã {done.returncode}): {done.stderr.strip()[:200]}"
        except subprocess.TimeoutExpired:
            note = f"PowerShell quá {timeout} giây"
        except OSError as exc:
            note = f"Không chạy được PowerShell: {exc}"

    files = ProjectTools(root).files(refresh=True)
    return {"command": "os.walk (dự phòng)", "files": files, "note": note}
