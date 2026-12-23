"""PHEDEV CLI design system: Obsidian & Gold palette, ANSI truecolor & layout utilities."""
from __future__ import annotations

import os
import re
import shutil
import sys
import unicodedata

# ── Obsidian & Gold + Cyber Accent Palette (matches web/style.css) ────────────
PALETTE = {
    "gold_hi":   "#f8e39b",
    "gold":      "#d9b45a",
    "gold_lo":   "#b5892e",
    "cyan":      "#58d1eb",
    "blue":      "#60a5fa",
    "violet":    "#c792ea",
    "emerald":   "#4ade80",
    "amber":     "#fbbf24",
    "orange":    "#f78c6c",
    "coral":     "#fb7185",
    "text":      "#e6e8ee",
    "soft":      "#b0b8c9",
    "muted":     "#6f7a90",
    "dim":       "#475569",
    "border":    "#3b465e",
    "surface":   "#1b2130",
    "surface2":  "#242c40",
    "obsidian":  "#0d1017",
    "code_bg":   "#111622",
    "diff_add":  "#112a1c",
    "diff_del":  "#2e141a",
    "diff_hdr":  "#152236",
    "pill_gold": "#2d2616",
    "pill_cyan": "#122933",
    "pill_ok":   "#132b1e",
    "pill_err":  "#33161e",
    "pill_vio":  "#251833",
    "pill_amb":  "#2e2311",
}

ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]")

# Safe Unicode glyph set with ASCII fallbacks
GLYPHS_UNI = {
    "tl": "╭", "tr": "╮", "bl": "╰", "br": "╯", "h": "─", "v": "│",
    "t_r": "├", "t_l": "┤", "t_d": "┬", "t_u": "┴", "x": "┼",
    "dh": "━", "dv": "┃",
    "dot": "●", "ring": "○", "diamond": "◆", "spark": "✦", "star": "★",
    "arrow": "›", "rarrow": "→", "check": "✓", "cross": "✕", "warn": "▲",
    "info": "ℹ", "play": "▸", "bolt": "⚡", "gear": "⚙", "folder": "▸",
    "file": "·", "tree_mid": "├─ ", "tree_end": "└─ ", "tree_bar": "│  ",
    "tree_gap": "   ", "bar_full": "█", "bar_mid": "▌", "bar_empty": "░",
    "hbar": "─", "quote": "┃", "bullet": "•", "prompt": "❯",
    "cont": "…", "spin": "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏",
}
GLYPHS_ASCII = {
    "tl": "+", "tr": "+", "bl": "+", "br": "+", "h": "-", "v": "|",
    "t_r": "+", "t_l": "+", "t_d": "+", "t_u": "+", "x": "+",
    "dh": "=", "dv": "|",
    "dot": "*", "ring": "o", "diamond": "*", "spark": "*", "star": "*",
    "arrow": ">", "rarrow": "->", "check": "OK", "cross": "X", "warn": "!",
    "info": "i", "play": ">", "bolt": "*", "gear": "*", "folder": "+",
    "file": "-", "tree_mid": "+-- ", "tree_end": "`-- ", "tree_bar": "|   ",
    "tree_gap": "    ", "bar_full": "#", "bar_mid": "=", "bar_empty": ".",
    "hbar": "-", "quote": "|", "bullet": "*", "prompt": ">",
    "cont": "...", "spin": "|/-\\",
}

_FORCE_COLOR: bool | None = None
_VT_ENABLED = False


def _enable_windows_vt() -> bool:
    global _VT_ENABLED
    if _VT_ENABLED:
        return True
    if sys.platform != "win32":
        _VT_ENABLED = True
        return True
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        ok = False
        for std_id in (-11, -12):  # STD_OUTPUT_HANDLE, STD_ERROR_HANDLE
            handle = kernel32.GetStdHandle(std_id)
            if handle and handle != -1:
                mode = ctypes.c_uint32()
                if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                    if kernel32.SetConsoleMode(handle, mode.value | 0x0004):
                        ok = True
        _VT_ENABLED = ok
        return ok
    except (OSError, AttributeError, ValueError):
        return False


def set_color_mode(enabled: bool | None) -> None:
    """Override color mode globally (True=force on, False=force off, None=auto)."""
    global _FORCE_COLOR
    _FORCE_COLOR = enabled
    if enabled is not False:
        _enable_windows_vt()


def color_enabled(stream=None) -> bool:
    stream = stream if stream is not None else sys.stdout
    if _FORCE_COLOR is not None:
        return _FORCE_COLOR
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("FORCE_COLOR") or os.environ.get("CLICOLOR_FORCE"):
        _enable_windows_vt()
        return True
    if not hasattr(stream, "isatty") or not stream.isatty():
        return False
    term = os.environ.get("TERM", "")
    if term == "dumb":
        return False
    if sys.platform == "win32":
        return _enable_windows_vt() or bool(
            os.environ.get("WT_SESSION") or os.environ.get("TERM_PROGRAM")
            or os.environ.get("ANSICON") or os.environ.get("ConEmuANSI") == "ON"
        )
    return True


def truecolor_enabled() -> bool:
    if not color_enabled():
        return False
    ct = os.environ.get("COLORTERM", "").lower()
    if ct in ("truecolor", "24bit"):
        return True
    if sys.platform == "win32":
        return bool(os.environ.get("WT_SESSION") or os.environ.get("TERM_PROGRAM")
                    or os.environ.get("VSCODE_PID") or _VT_ENABLED)
    term = os.environ.get("TERM", "").lower()
    return "256color" in term or "kitty" in term or "wezterm" in term or "alacritty" in term or "xterm" in term


def unicode_enabled(stream=None) -> bool:
    stream = stream if stream is not None else sys.stdout
    enc = (getattr(stream, "encoding", "") or "utf-8").lower()
    if "utf" in enc:
        return True
    try:
        "╭─✦❯✓".encode(enc)
        return True
    except (UnicodeEncodeError, LookupError):
        return False


def glyph(name: str, stream=None) -> str:
    table = GLYPHS_UNI if unicode_enabled(stream) else GLYPHS_ASCII
    return table.get(name, name)


def term_width(default: int = 100, min_w: int = 44, max_w: int = 128) -> int:
    try:
        cols = shutil.get_terminal_size((default, 30)).columns
    except OSError:
        cols = default
    return max(min_w, min(cols, max_w))


# ── Color Conversion & Styling ────────────────────────────────────────────────
def _hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _rgb_to_ansi256(r: int, g: int, b: int) -> int:
    if r == g == b:
        if r < 8:
            return 16
        if r > 248:
            return 231
        return round(((r - 8) / 247) * 24) + 232
    return 16 + 36 * round(r / 255 * 5) + 6 * round(g / 255 * 5) + round(b / 255 * 5)


def _resolve_color(color: str | None) -> str | None:
    if not color:
        return None
    return PALETTE.get(color, color)


def sgr(fg_color: str | None = None, bg_color: str | None = None,
        bold: bool = False, dim: bool = False, italic: bool = False,
        underline: bool = False, strike: bool = False) -> str:
    if not color_enabled():
        return ""
    codes: list[str] = []
    if bold:
        codes.append("1")
    if dim:
        codes.append("2")
    if italic:
        codes.append("3")
    if underline:
        codes.append("4")
    if strike:
        codes.append("9")
    tc = truecolor_enabled()
    fg_hex = _resolve_color(fg_color)
    if fg_hex and fg_hex.startswith("#"):
        r, g, b = _hex_to_rgb(fg_hex)
        codes.append(f"38;2;{r};{g};{b}" if tc else f"38;5;{_rgb_to_ansi256(r, g, b)}")
    bg_hex = _resolve_color(bg_color)
    if bg_hex and bg_hex.startswith("#"):
        r, g, b = _hex_to_rgb(bg_hex)
        codes.append(f"48;2;{r};{g};{b}" if tc else f"48;5;{_rgb_to_ansi256(r, g, b)}")
    return f"\x1b[{';'.join(codes)}m" if codes else ""


RESET = "\x1b[0m"


def style(text: str, fg: str | None = None, bg: str | None = None,
          bold: bool = False, dim: bool = False, italic: bool = False,
          underline: bool = False, strike: bool = False) -> str:
    if not text:
        return ""
    prefix = sgr(fg, bg, bold=bold, dim=dim, italic=italic, underline=underline, strike=strike)
    if not prefix:
        return text
    return f"{prefix}{text}{RESET}"


def fg(text: str, color: str, bold: bool = False, dim: bool = False) -> str:
    return style(text, fg=color, bold=bold, dim=dim)


def muted(text: str) -> str:
    return style(text, fg="muted")


def gold(text: str, bold: bool = False) -> str:
    return style(text, fg="gold", bold=bold)


def cyan(text: str, bold: bool = False) -> str:
    return style(text, fg="cyan", bold=bold)


def ok(text: str, bold: bool = False) -> str:
    return style(text, fg="emerald", bold=bold)


def warn(text: str, bold: bool = False) -> str:
    return style(text, fg="amber", bold=bold)


def err(text: str, bold: bool = False) -> str:
    return style(text, fg="coral", bold=bold)


def violet(text: str, bold: bool = False) -> str:
    return style(text, fg="violet", bold=bold)


def gradient_text(text: str, start_hex: str = "#f8e39b", mid_hex: str = "#d9b45a",
                  end_hex: str = "#58d1eb", bold: bool = False) -> str:
    if not color_enabled() or not text:
        return text
    r1, g1, b1 = _hex_to_rgb(_resolve_color(start_hex) or start_hex)
    r2, g2, b2 = _hex_to_rgb(_resolve_color(mid_hex) or mid_hex)
    r3, g3, b3 = _hex_to_rgb(_resolve_color(end_hex) or end_hex)
    tc = truecolor_enabled()
    chars = list(text)
    visible = [i for i, ch in enumerate(chars) if ch != " "]
    total = max(1, len(visible) - 1)
    rank = {idx: pos for pos, idx in enumerate(visible)}
    out: list[str] = []
    bcode = "1;" if bold else ""
    for i, ch in enumerate(chars):
        if ch == " ":
            out.append(ch)
            continue
        t = rank[i] / total
        if t < 0.5:
            u = t * 2
            r = int(r1 + (r2 - r1) * u)
            g = int(g1 + (g2 - g1) * u)
            b = int(b1 + (b2 - b1) * u)
        else:
            u = (t - 0.5) * 2
            r = int(r2 + (r3 - r2) * u)
            g = int(g2 + (g3 - g2) * u)
            b = int(b2 + (b3 - b2) * u)
        if tc:
            out.append(f"\x1b[{bcode}38;2;{r};{g};{b}m{ch}")
        else:
            out.append(f"\x1b[{bcode}38;5;{_rgb_to_ansi256(r, g, b)}m{ch}")
    out.append(RESET)
    return "".join(out)


# ── ANSI-Safe Width, Truncation & Wrapping ────────────────────────────────────
def strip_ansi(text: str) -> str:
    return ANSI_RE.sub("", text)


def _char_width(ch: str) -> int:
    if unicodedata.combining(ch):
        return 0
    cat = unicodedata.category(ch)
    if cat in ("Cf", "Mn", "Me"):
        return 0
    ea = unicodedata.east_asian_width(ch)
    if ea in ("W", "F"):
        return 2
    return 1


def visible_len(text: str) -> int:
    plain = strip_ansi(text)
    return sum(_char_width(ch) for ch in plain)


def pad_ansi(text: str, width: int, align: str = "left") -> str:
    gap = width - visible_len(text)
    if gap <= 0:
        return text
    if align == "right":
        return " " * gap + text
    if align == "center":
        left = gap // 2
        return " " * left + text + " " * (gap - left)
    return text + " " * gap


def truncate_ansi(text: str, width: int, ellipsis: str = "…") -> str:
    if width <= 0:
        return ""
    if visible_len(text) <= width:
        return text
    ell_w = visible_len(ellipsis)
    if not unicode_enabled():
        ellipsis = "..."
        ell_w = 3
    budget = max(0, width - ell_w)
    out: list[str] = []
    cur = 0
    pos = 0
    has_ansi = False
    while pos < len(text):
        m = ANSI_RE.match(text, pos)
        if m:
            out.append(m.group(0))
            has_ansi = True
            pos = m.end()
            continue
        ch = text[pos]
        cw = _char_width(ch)
        if cur + cw > budget:
            break
        out.append(ch)
        cur += cw
        pos += 1
    out.append(ellipsis)
    if has_ansi:
        out.append(RESET)
    return "".join(out)


def wrap_ansi(text: str, width: int) -> list[str]:
    """Wrap ANSI-styled text by visible column width, preserving word boundaries."""
    if width <= 1:
        return [text]
    result: list[str] = []
    for raw_line in text.splitlines() or [""]:
        if visible_len(raw_line) <= width:
            result.append(raw_line)
            continue
        tokens = re.findall(r"\x1b\[[0-9;?]*[ -/]*[@-~]| +|\S+", raw_line)
        line: list[str] = []
        line_w = 0
        active_sgr = ""
        is_continuation = False
        for tok in tokens:
            if ANSI_RE.fullmatch(tok):
                line.append(tok)
                active_sgr = "" if tok == RESET else active_sgr + tok
                continue
            tw = visible_len(tok)
            if tok.strip() == "":
                if line_w == 0 and is_continuation:
                    continue
                if line_w + tw <= width:
                    line.append(tok)
                    line_w += tw
                else:
                    if active_sgr:
                        line.append(RESET)
                    result.append("".join(line).rstrip())
                    line = [active_sgr] if active_sgr else []
                    line_w = 0
                    is_continuation = True
                continue
            if line_w + tw <= width:
                line.append(tok)
                line_w += tw
            elif tw > width:
                # Hard-break very long token (e.g. URL, path, hash)
                pos = 0
                while pos < len(tok):
                    ch = tok[pos]
                    cw = _char_width(ch)
                    if line_w + cw > width and line_w > 0:
                        if active_sgr:
                            line.append(RESET)
                        result.append("".join(line))
                        line = [active_sgr] if active_sgr else []
                        line_w = 0
                        is_continuation = True
                    line.append(ch)
                    line_w += cw
                    pos += 1
            else:
                if line_w > 0:
                    if active_sgr:
                        line.append(RESET)
                    result.append("".join(line).rstrip())
                    line = [active_sgr] if active_sgr else []
                    line_w = 0
                    is_continuation = True
                line.append(tok)
                line_w += tw
        result.append("".join(line).rstrip())
    return result or [""]
