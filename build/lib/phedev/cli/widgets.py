"""High-craft reusable CLI widgets: banners, panels, tables, diffs, trees, gauges, spinners."""
from __future__ import annotations

import sys
import threading
import time
from collections.abc import Iterable

from phedev.cli import theme

LOGO_LINES = [
    "██████╗ ██╗  ██╗███████╗██████╗ ███████╗██╗   ██╗",
    "██╔══██╗██║  ██║██╔════╝██╔══██╗██╔════╝██║   ██║",
    "██████╔╝███████║█████╗  ██║  ██║█████╗  ██║   ██║",
    "██╔═══╝ ██╔══██║██╔══╝  ██║  ██║██╔══╝  ╚██╗ ██╔╝",
    "██║     ██║  ██║███████╗██████╔╝███████╗ ╚████╔╝ ",
    "╚═╝     ╚═╝  ╚═╝╚══════╝╚═════╝ ╚══════╝  ╚═══╝  ",
]

COMPACT_LOGO = "◆ PHEDEV AI VIP 3.0"


def badge(text: str, fg_color: str = "gold", bg_color: str | None = None, bold: bool = True) -> str:
    if not theme.color_enabled():
        return f"[{text}]"
    pad = f" {text} " if bg_color else text
    return theme.style(pad, fg=fg_color, bg=bg_color, bold=bold)


def hr(label: str = "", color: str = "border", width: int | None = None) -> str:
    w = width or theme.term_width()
    h = theme.glyph("h")
    if not label:
        return theme.fg(h * w, color)
    mid = f" {label} "
    side = max(2, w - theme.visible_len(mid) - 2)
    return theme.fg(h * 2, color) + mid + theme.fg(h * side, color)


def panel(lines: str | Iterable[str], title: str = "", subtitle: str = "",
          border_color: str = "border", title_color: str = "gold",
          padding: int = 1, width: int | None = None, icon: str = "") -> str:
    w = width or theme.term_width()
    inner = max(12, w - 2 - padding * 2)
    tl, tr, bl, br = theme.glyph("tl"), theme.glyph("tr"), theme.glyph("bl"), theme.glyph("br")
    h, v = theme.glyph("h"), theme.glyph("v")

    if isinstance(lines, str):
        raw_lines = lines.splitlines() or [""]
    else:
        raw_lines = []
        for item in lines:
            raw_lines.extend(str(item).splitlines() or [""])
        if not raw_lines:
            raw_lines = [""]

    wrapped: list[str] = []
    for line in raw_lines:
        wrapped.extend(theme.wrap_ansi(line, inner))

    # Top border
    title_part = ""
    if title:
        prefix = f"{icon} " if icon else ""
        title_part = f" {theme.style(prefix + title, fg=title_color, bold=True)} "
    sub_part = f" {theme.muted(subtitle)} " if subtitle else ""
    fill = w - 2 - 1 - theme.visible_len(title_part) - theme.visible_len(sub_part)
    if fill < 1:
        sub_part = ""
        fill = max(0, w - 2 - 1 - theme.visible_len(title_part))
    top = (theme.fg(tl + h, border_color) + title_part
           + theme.fg(h * fill, border_color) + sub_part + theme.fg(tr, border_color))

    pad_s = " " * padding
    body = [
        theme.fg(v, border_color) + pad_s + theme.pad_ansi(line, inner) + pad_s + theme.fg(v, border_color)
        for line in wrapped
    ]
    bot = theme.fg(bl + h * (w - 2) + br, border_color)
    return "\n".join([top, *body, bot])


def banner(version: str = "3.0.0", server_online: bool = False, model: str = "",
           skills_count: int = 0, mode: str = "agent", workspace: str = "",
           allow_write: bool = False, allow_exec: bool = False,
           ram_free_gb: float = 0.0, gpu: str = "", compact: bool = False) -> str:
    w = theme.term_width()
    sp = theme.glyph("spark")
    dot = theme.glyph("dot")
    out: list[str] = [""]

    use_big = (not compact) and w >= 62 and theme.unicode_enabled()
    if use_big:
        for i, line in enumerate(LOGO_LINES):
            if i < 2:
                out.append("  " + theme.gradient_text(line, "#f8e39b", "#e8c468", "#58d1eb", bold=True))
            elif i < 4:
                out.append("  " + theme.gradient_text(line, "#e8c468", "#d9b45a", "#4ac1de", bold=True))
            else:
                out.append("  " + theme.gradient_text(line, "#c49a3c", "#a37b26", "#c792ea", bold=True))
        tagline = (f"  {theme.style(f'PHEDEV AI VIP {version}', fg='gold_hi', bold=True)} "
                   f"{theme.fg('·', 'dim')} "
                   f"{theme.fg('Autonomous Agents Studio', 'soft')} "
                   f"{theme.fg('·', 'dim')} "
                   f"{theme.fg('GGUF + 170 Skills + APK Lab', 'cyan')}")
        out.append(tagline)
    else:
        title = theme.gradient_text(f"◆ PHEDEV AI VIP {version}", "#f8e39b", "#d9b45a", "#58d1eb", bold=True)
        out.append(f"  {title}  {theme.muted('AI Agents CLI')}")

    out.append("")

    # Compact telemetry card
    srv = (badge(f"{dot} ONLINE", "emerald", "pill_ok") if server_online
           else badge(f"{dot} OFFLINE", "coral", "pill_err"))
    mode_b = (badge(f"{sp} AGENT MODE", "gold_hi", "pill_gold") if mode == "agent"
              else badge(f"{sp} CHAT MODE", "cyan", "pill_cyan"))
    write_b = (badge("WRITE ON", "amber", "pill_amb") if allow_write
               else theme.fg("write:ask", "dim"))
    exec_b = (badge("EXEC ON", "coral", "pill_err") if allow_exec
              else theme.fg("exec:off", "dim"))

    model_label = theme.truncate_ansi(model or "auto-route", max(14, w - 42))
    info_lines = [
        f"{srv} {mode_b}  {write_b}  {exec_b}",
        f"{theme.muted('Model:')} {theme.fg(model_label, 'text', bold=True)}   "
        f"{theme.muted('Skills:')} {theme.violet(str(skills_count), bold=True)}"
        + (f"   {theme.muted('RAM free:')} {theme.ok(f'{ram_free_gb:.1f} GB')}" if ram_free_gb > 0 else ""),
    ]
    if workspace:
        ws_short = theme.truncate_ansi(workspace, max(20, w - 18))
        info_lines.append(f"{theme.muted('Workspace:')} {theme.cyan(ws_short)}")
    if gpu:
        info_lines.append(f"{theme.muted('GPU:')} {theme.fg(theme.truncate_ansi(gpu, max(20, w - 14)), 'gold')}")

    out.append(panel(info_lines, title="SESSION", subtitle=f"v{version}", border_color="border",
                     title_color="gold", width=min(w, 88), icon=sp))
    return "\n".join(out)


def kv_grid(items: list[tuple[str, str]], title: str = "", border_color: str = "border",
            title_color: str = "gold", width: int | None = None, icon: str = "") -> str:
    if not items:
        return ""
    key_w = min(24, max(theme.visible_len(k) for k, _ in items) + 1)
    lines = [f"{theme.muted(theme.pad_ansi(k, key_w))}  {v}" for k, v in items]
    return panel(lines, title=title, border_color=border_color, title_color=title_color,
                 width=width, icon=icon)


def table(headers: list[str], rows: list[list[str]], alignments: list[str] | None = None,
          title: str = "", footer: str = "", max_width: int | None = None) -> str:
    if not headers:
        return ""
    w = max_width or theme.term_width()
    ncols = len(headers)
    aligns = alignments or ["left"] * ncols
    col_w = [theme.visible_len(h) for h in headers]
    for row in rows:
        for i in range(min(ncols, len(row))):
            col_w[i] = max(col_w[i], theme.visible_len(str(row[i])))

    # Shrink widest columns gently if exceeding terminal width
    sep_total = (ncols - 1) * 2 + 2
    while sum(col_w) + sep_total > w and max(col_w) > 10:
        idx = max(range(ncols), key=lambda i: col_w[i])
        col_w[idx] -= 1

    out: list[str] = []
    h = theme.glyph("h")
    if title:
        out.append(f"  {theme.style(theme.glyph('spark') + ' ' + title, fg='gold', bold=True)}")
    hdr_cells = [
        theme.style(theme.pad_ansi(theme.truncate_ansi(headers[i], col_w[i]), col_w[i], aligns[i]),
                    fg="cyan", bold=True)
        for i in range(ncols)
    ]
    out.append(" " + "  ".join(hdr_cells))
    rule_w = min(w, sum(col_w) + sep_total)
    out.append(theme.fg(h * rule_w, "border"))
    for row in rows:
        cells = []
        for i in range(ncols):
            val = str(row[i]) if i < len(row) else ""
            cells.append(theme.pad_ansi(theme.truncate_ansi(val, col_w[i]), col_w[i], aligns[i]))
        out.append(" " + "  ".join(cells))
    if footer:
        out.append(theme.fg(h * rule_w, "border"))
        out.append(" " + theme.muted(footer))
    return "\n".join(out)


def gauge(label: str, used: float, total: float, width: int = 24,
          unit: str = "GB", label_width: int = 10) -> str:
    pct = (used / total) if total > 0 else 0.0
    pct = max(0.0, min(1.0, pct))
    filled = int(round(pct * width))
    empty = max(0, width - filled)
    color = "emerald" if pct < 0.65 else ("amber" if pct < 0.85 else "coral")
    bar = (theme.fg(theme.glyph("bar_full") * filled, color)
           + theme.fg(theme.glyph("bar_empty") * empty, "dim"))
    lbl = theme.muted(theme.pad_ansi(label, label_width))
    stat = theme.fg(f"{pct * 100:4.0f}%", color, bold=True)
    detail = theme.fg(f"{used:.1f}/{total:.1f} {unit}", "soft")
    return f"{lbl} [{bar}] {stat}  {detail}"


def progress_bar(done: int, total: int, elapsed: float, width: int = 28,
                 label: str = "") -> str:
    speed = done / elapsed if elapsed > 0.05 else 0.0
    mb_done = done / (1024 * 1024)
    mb_spd = speed / (1024 * 1024)
    if total > 0:
        pct = min(1.0, done / total)
        filled = int(round(pct * width))
        bar = (theme.fg(theme.glyph("bar_full") * filled, "gold")
               + theme.fg(theme.glyph("bar_empty") * (width - filled), "dim"))
        mb_tot = total / (1024 * 1024)
        eta = (total - done) / speed if speed > 0 else 0
        eta_s = f"{int(eta // 60)}m{int(eta % 60):02d}s" if eta >= 60 else f"{eta:.0f}s"
        return (f"  {theme.cyan(label + ' ') if label else ''}[{bar}] "
                f"{theme.gold(f'{pct * 100:5.1f}%', bold=True)} "
                f"{theme.fg(f'{mb_done:.1f}/{mb_tot:.1f} MB', 'soft')} "
                f"{theme.muted(f'{mb_spd:.1f} MB/s • ETA {eta_s}')}")
    return (f"  {theme.cyan(label + ' ') if label else ''}"
            f"{theme.gold(f'{mb_done:.1f} MB', bold=True)} {theme.muted(f'{mb_spd:.1f} MB/s')}")


def tree(root_label: str, paths: list[str], max_items: int = 80) -> str:
    """Render a colorized nested file tree from relative POSIX paths."""
    root: dict = {}
    shown = paths[:max_items]
    for p in shown:
        parts = [seg for seg in p.replace("\\", "/").split("/") if seg]
        node = root
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        if parts:
            node.setdefault(parts[-1], None)

    out = [f"  {theme.gold(theme.glyph('diamond') + ' ' + root_label, bold=True)}"]

    def walk(node: dict, prefix: str) -> None:
        items = sorted(node.items(), key=lambda kv: (kv[1] is None, kv[0].lower()))
        for idx, (name, child) in enumerate(items):
            last = idx == len(items) - 1
            branch = theme.fg(theme.glyph("tree_end" if last else "tree_mid"), "dim")
            next_prefix = prefix + theme.fg(theme.glyph("tree_gap" if last else "tree_bar"), "dim")
            if isinstance(child, dict):
                out.append(f"  {prefix}{branch}{theme.cyan(name + '/', bold=True)}")
                walk(child, next_prefix)
            else:
                ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
                c = "gold" if ext in ("py", "js", "ts", "tsx", "jsx", "rs", "go", "java", "kt") else (
                    "violet" if ext in ("md", "json", "toml", "yaml", "yml") else (
                        "amber" if ext in ("apk", "gguf", "smali", "dex") else "text"))
                out.append(f"  {prefix}{branch}{theme.fg(name, c)}")

    walk(root, "")
    if len(paths) > max_items:
        out.append(f"  {theme.muted(f'... and {len(paths) - max_items} more file(s)')}")
    return "\n".join(out)


def diff_view(diff_text: str, title: str = "", max_lines: int = 80, width: int | None = None) -> str:
    """Colorized unified diff viewer with line counts and bordered header."""
    w = width or theme.term_width()
    lines = diff_text.splitlines()
    if not lines:
        return theme.muted("  (no textual changes)")
    added = sum(1 for ln in lines if ln.startswith("+") and not ln.startswith("+++"))
    removed = sum(1 for ln in lines if ln.startswith("-") and not ln.startswith("---"))
    hdr_name = title or "diff"
    stat = (f"{theme.ok(f'+{added}', bold=True)} {theme.err(f'-{removed}', bold=True)}")
    tl, tr, bl, br = theme.glyph("tl"), theme.glyph("tr"), theme.glyph("bl"), theme.glyph("br")
    h, v = theme.glyph("h"), theme.glyph("v")
    title_s = f" {theme.gold(theme.glyph('play') + ' ' + hdr_name, bold=True)} "
    stat_s = f" {stat} "
    fill = max(1, w - 2 - 1 - theme.visible_len(title_s) - theme.visible_len(stat_s))
    out = [theme.fg(tl + h, "border") + title_s + theme.fg(h * fill, "border") + stat_s + theme.fg(tr, "border")]

    inner = max(16, w - 4)
    old_no = new_no = 0
    displayed = lines[:max_lines]
    for raw in displayed:
        if raw.startswith("@@"):
            # Parse @@ -old,n +new,m @@
            try:
                parts = raw.split(" ")
                old_no = int(parts[1].lstrip("-").split(",")[0])
                new_no = int(parts[2].lstrip("+").split(",")[0])
            except (IndexError, ValueError):
                pass
            txt = theme.truncate_ansi(raw, inner)
            row = theme.style(theme.pad_ansi(txt, inner), fg="cyan", bg="diff_hdr", bold=True)
        elif raw.startswith("---") or raw.startswith("+++"):
            txt = theme.truncate_ansi(raw, inner)
            row = theme.style(theme.pad_ansi(txt, inner), fg="muted", bg="surface")
        elif raw.startswith("+"):
            gutter = f"{'':>4} {new_no:>4} + "
            new_no += 1
            body = theme.truncate_ansi(raw[1:], max(8, inner - len(gutter)))
            row = theme.style(theme.pad_ansi(gutter + body, inner), fg="emerald", bg="diff_add")
        elif raw.startswith("-"):
            gutter = f"{old_no:>4} {'':>4} - "
            old_no += 1
            body = theme.truncate_ansi(raw[1:], max(8, inner - len(gutter)))
            row = theme.style(theme.pad_ansi(gutter + body, inner), fg="coral", bg="diff_del")
        else:
            gutter = f"{old_no:>4} {new_no:>4}   "
            old_no += 1
            new_no += 1
            body = theme.truncate_ansi(raw[1:] if raw.startswith(" ") else raw, max(8, inner - len(gutter)))
            row = theme.style(theme.pad_ansi(gutter + body, inner), fg="soft")
        out.append(theme.fg(v, "border") + " " + row + " " + theme.fg(v, "border"))

    if len(lines) > max_lines:
        msg = f"... {len(lines) - max_lines} more line(s) (use [d] to inspect full diff)"
        out.append(theme.fg(v, "border") + " " + theme.pad_ansi(theme.muted(msg), inner) + " " + theme.fg(v, "border"))
    out.append(theme.fg(bl + h * (w - 2) + br, "border"))
    return "\n".join(out)


def status_bar(parts: list[str]) -> str:
    sep = theme.fg(f" {theme.glyph('v')} ", "dim")
    return sep.join(p for p in parts if p)


class Spinner:
    """Thread-safe braille spinner with live elapsed timer; quiet on non-TTY."""

    def __init__(self, text: str = "Working...", color: str = "gold", stream=None):
        self.text = text
        self.color = color
        self.stream = stream if stream is not None else sys.stdout
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._started = 0.0
        self._active = theme.color_enabled(self.stream) and hasattr(self.stream, "isatty") and self.stream.isatty()
        self._lock = threading.Lock()
        self._last_len = 0

    def update(self, text: str) -> None:
        with self._lock:
            self.text = text

    def _run(self) -> None:
        frames = theme.glyph("spin", self.stream)
        idx = 0
        while not self._stop.is_set():
            elapsed = time.monotonic() - self._started
            with self._lock:
                msg = self.text
            frame = frames[idx % len(frames)]
            idx += 1
            line = (f"  {theme.fg(frame, self.color, bold=True)} "
                    f"{theme.fg(msg, 'soft')} "
                    f"{theme.fg(f'{elapsed:.1f}s', 'dim')}")
            vis = theme.visible_len(line)
            pad = " " * max(0, self._last_len - vis)
            self._last_len = vis
            try:
                self.stream.write(f"\r{line}{pad}")
                self.stream.flush()
            except OSError:
                break
            self._stop.wait(0.08)

    def start(self) -> Spinner:
        self._started = time.monotonic()
        if not self._active:
            return self
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        return self

    def stop(self, final_line: str | None = None) -> float:
        elapsed = time.monotonic() - self._started if self._started else 0.0
        if self._thread is not None:
            self._stop.set()
            self._thread.join(timeout=1.0)
            self._thread = None
            clear = "\r" + " " * (self._last_len + 2) + "\r"
            try:
                self.stream.write(clear)
                self.stream.flush()
            except OSError:
                pass
        if final_line is not None:
            try:
                self.stream.write(final_line + "\n")
                self.stream.flush()
            except OSError:
                pass
        return elapsed

    def __enter__(self) -> Spinner:
        return self.start()

    def __exit__(self, *_exc) -> None:
        self.stop()
