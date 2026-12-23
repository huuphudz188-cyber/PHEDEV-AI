"""Create PHEDEV-AI-VIP-3.0.zip next to the project (no models, data or caches)."""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "PHEDEV-AI-VIP-3.0.zip"
SKIP = {"__pycache__", ".venv", ".git", ".pytest_cache", "phedev_ai.egg-info"}

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        if not path.is_file() or SKIP & set(rel.parts) or path.suffix in (".gguf", ".part"):
            continue
        if rel.parts[0] == "data" and rel.name != ".gitkeep":
            continue
        archive.write(path, Path(ROOT.name) / rel)
print(OUT, OUT.stat().st_size, "bytes")
