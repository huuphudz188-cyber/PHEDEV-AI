"""GGUF discovery, routing and explicit, user-confirmed downloads."""
from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import urlparse

import httpx

CATEGORIES = ("coding", "general", "reasoning", "android", "lightweight")
QUANT = re.compile(r"(?i)(?:^|[-_.])(I?Q[234568](?:_[0-9A-Z]+)*|F16|F32|BF16)(?=$|[-_.])")


class ModelError(Exception):
    pass


@dataclass
class Model:
    name: str
    path: str
    category: str
    size: int
    quantization: str

    def dict(self) -> dict:
        return asdict(self)


class ModelManager:
    def __init__(self, root: Path):
        self.root = root

    def list(self) -> list[Model]:
        found = []
        for path in sorted(self.root.rglob("*.gguf")):
            rel = path.relative_to(self.root)
            category = rel.parts[0] if len(rel.parts) > 1 else "general"
            quant = QUANT.search(path.stem)
            found.append(Model(path.stem, str(path), category, path.stat().st_size,
                               quant.group(1).upper() if quant else "unknown"))
        return found

    def get(self, name: str) -> Model:
        for model in self.list():
            if name in (model.name, model.name + ".gguf"):
                return model
        raise ModelError(f"Model not found: {name!r}. Put a .gguf file under {self.root}")

    def route(self, intent: str, ram_free: int = 0) -> Model:
        """Pick by task category, skipping models that clearly do not fit in RAM."""
        models = self.list()
        if not models:
            raise ModelError(f"No GGUF model installed under {self.root}")
        fit = [m for m in models if not ram_free or m.size * 1.2 < ram_free] or \
            [min(models, key=lambda m: m.size)]
        wanted = {"code": "coding", "debug": "coding", "android": "android",
                  "analyze": "reasoning", "architecture": "reasoning"}.get(intent, "general")
        for category in (wanted, "general", "lightweight"):
            matches = [m for m in fit if m.category == category]
            if matches:
                return max(matches, key=lambda m: m.size)
        return fit[0]

    @staticmethod
    def resolve_source(source: str) -> str:
        """Accept an https URL or hf:owner/repo/file.gguf."""
        if source.startswith("hf:"):
            parts = source[3:].split("/", 2)
            if len(parts) != 3:
                raise ModelError("Use hf:owner/repo/file.gguf")
            return f"https://huggingface.co/{parts[0]}/{parts[1]}/resolve/main/{parts[2]}"
        if not source.startswith("https://"):
            raise ModelError("Source must be https://... or hf:owner/repo/file.gguf")
        return source

    def pull(self, source: str, category: str = "general", confirm: bool = False,
             on_progress: Callable[[int, int], None] | None = None) -> dict:
        url = self.resolve_source(source)
        name = Path(urlparse(url).path).name
        if category not in CATEGORIES:
            raise ModelError(f"Category must be one of {', '.join(CATEGORIES)}")
        if not re.fullmatch(r"[\w.\-]+\.gguf", name):
            raise ModelError("URL must end in a plain .gguf file name")
        target = self.root / category / name
        if target.exists():
            raise ModelError(f"Already downloaded: {target}")
        with httpx.stream("GET", url, follow_redirects=True, timeout=60) as response:
            response.raise_for_status()
            size = int(response.headers.get("content-length", 0))
            if not confirm:
                return {"status": "confirmation_required", "url": url, "size": size,
                        "target": str(target)}
            target.parent.mkdir(parents=True, exist_ok=True)
            part = target.with_suffix(".part")
            done = 0
            try:
                with part.open("wb") as fh:
                    for chunk in response.iter_bytes(1 << 20):
                        fh.write(chunk)
                        done += len(chunk)
                        if on_progress is not None:
                            on_progress(done, size)
                if size and done != size:
                    raise ModelError(f"Incomplete download: {done}/{size} bytes")
                with part.open("rb") as fh:
                    if fh.read(4) != b"GGUF":
                        raise ModelError("Downloaded file is not a GGUF model")
                part.replace(target)
            finally:
                part.unlink(missing_ok=True)
        return {"status": "success", "path": str(target), "size": done}
