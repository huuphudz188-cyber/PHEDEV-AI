#!/data/data/com.termux/files/usr/bin/bash
cd "$(dirname "$0")/../.."
.venv/bin/phedev stop
command -v termux-wake-unlock >/dev/null && termux-wake-unlock
