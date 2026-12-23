#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
cd "$(dirname "$0")/../.."
command -v termux-wake-lock >/dev/null && termux-wake-lock
exec .venv/bin/phedev server
