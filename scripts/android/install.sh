#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
cd "$(dirname "$0")/../.."
pkg update -y
pkg install -y python rust binutils llama-cpp   # rust builds pydantic-core
python -m venv .venv
.venv/bin/pip install -e .
.venv/bin/phedev doctor || true
echo "Put a small GGUF in models/lightweight/, then: bash scripts/android/start.sh"
