"""Block & streaming Markdown renderer with Pygments truecolor code highlighting."""
from __future__ import annotations

import re
import sys

from phedev.cli import theme

try:
    from pygments import highlight as _pg_highlight
    from pygments.formatters import TerminalTrueColorFormatter, Terminal256Formatter
    from pygments.lexers import TextLexer, get_lexer_by_name, guess_lexer
    from pygments.util import ClassNotFound
    _HAS_PYGMENTS = True
except ImportError:
    _HAS_PYGMENTS = False


_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
_FENCE_RE = re.compile(r"^\s*```([\w+\-#.]*)\s*$")
_HR_RE = re.compile(r"^\s*(?:[-*_]\s*){3,}$")
_UL_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
_OL_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
_QUOTE_RE = re.compile(r"^>\s?(.*)$")

_INLINE_CODE_RE = re.compile(r"`([^`\n]+)`")
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_BOLD_RE = re.compile(r"\*\*([^*]+)\*\*|__([^_]+)__")
_ITALIC_RE = re.compile(r"(?<!\*)\*([^*\n]+)\*(?!\*)")
_STRIKE_RE = re.compile(r"~~([^~]+)~~")


def _highlight_code(code: str, lang: str = "") -> list[str]:
    if not _HAS_PYGMENTS or not theme.color_enabled():
        return code.splitlines() or [""]
    try:
        if lang:
            lexer = get_lexer_by_name(lang, stripall=False)
        else:
            lexer = guess_lexer(code) if len(code.strip()) > 20 else TextLexer()
    except (ClassNotFound, ValueError):
        lexer = TextLexer()
    try:
        fmt = (TerminalTrueColorFormatter(style="monokai")
               if theme.truecolor_enabled()
               else Terminal256Formatter(style="monokai"))
        rendered = _pg_highlight(code, lexer, fmt)
    except Exception:
        return code.splitlines() or [""]
    lines = rendered.splitlines()
    # Pygments adds trailing newline causing an extra empty line only if source didn't
    if not code.endswith("\n") and lines and lines[-1] == "":
        lines.pop()
    return lines or [""]


def render_code_block(code: str, lang: str = "", width: int | None = None,
                      indent: str = "  ") -> str:
    w = (width or theme.term_width()) - theme.visible_len(indent)
    w = max(24, w)
    tl, tr, bl, br = theme.glyph("tl"), theme.glyph("tr"), theme.glyph("bl"), theme.glyph("br")
    h, v = theme.glyph("h"), theme.glyph("v")
    label = (lang or "code").lower()
    hdr = f" {theme.style(label, fg='cyan', bold=True)} "
    fill = max(1, w - 2 - 1 - theme.visible_len(hdr))
    top = indent + theme.fg(tl + h, "border") + hdr + theme.fg(h * fill + tr, "border")

    raw_lines = code.splitlines() or [""]
    highlighted = _highlight_code(code, lang)
    while len(highlighted) < len(raw_lines):
        highlighted.append(raw_lines[len(highlighted)])
    gutter_w = max(2, len(str(len(raw_lines))))
    inner_w = max(12, w - 4 - gutter_w - 3)

    body = []
    for idx, hline in enumerate(highlighted, 1):
        num = theme.fg(f"{idx:>{gutter_w}}", "dim")
        sep = theme.fg(" │ " if theme.unicode_enabled() else " | ", "dim")
        # Keep code readable without hard truncation when possible
        content = hline.rstrip("\r\n")
        if theme.visible_len(content) > inner_w:
            content = theme.truncate_ansi(content, inner_w)
        body.append(indent + theme.fg(v, "border") + " " + num + sep
                    + theme.pad_ansi(content, inner_w) + " " + theme.fg(v, "border"))
    bot = indent + theme.fg(bl + h * (w - 2) + br, "border")
    return "\n".join([top, *body, bot])


def render_inline(text: str) -> str:
    if not theme.color_enabled():
        return text
    placeholders: list[str] = []

    def stash(styled: str) -> str:
        placeholders.append(styled)
        return f"\x00P{len(placeholders) - 1}\x00"

    def code_sub(m: re.Match) -> str:
        return stash(theme.style(f" {m.group(1)} ", fg="gold_hi", bg="surface"))

    out = _INLINE_CODE_RE.sub(code_sub, text)
    out = _LINK_RE.sub(lambda m: stash(
        theme.style(m.group(1), fg="cyan", underline=True)
        + theme.fg(f" ({m.group(2)})", "dim")
    ), out)
    out = _BOLD_RE.sub(lambda m: theme.style(m.group(1) or m.group(2), fg="text", bold=True), out)
    out = _STRIKE_RE.sub(lambda m: theme.style(m.group(1), fg="muted", strike=True), out)
    out = _ITALIC_RE.sub(lambda m: theme.style(m.group(1), fg="soft", italic=True), out)
    for i, val in enumerate(placeholders):
        out = out.replace(f"\x00P{i}\x00", val)
    return out


def render_line(line: str, width: int | None = None, indent: str = "  ") -> str:
    w = width or theme.term_width()
    m = _HEADING_RE.match(line)
    if m:
        level = len(m.group(1))
        text = render_inline(m.group(2).strip())
        if level == 1:
            return (f"\n{indent}{theme.style(theme.glyph('spark') + ' ' + m.group(2).strip(), fg='gold_hi', bold=True)}\n"
                    f"{indent}{theme.fg(theme.glyph('dh') * min(48, max(12, theme.visible_len(m.group(2)) + 2)), 'gold_lo')}")
        if level == 2:
            return f"\n{indent}{theme.style('▸ ' + m.group(2).strip(), fg='cyan', bold=True)}"
        return f"{indent}{theme.style(m.group(2).strip(), fg='violet', bold=True)}"

    if _HR_RE.match(line):
        return f"{indent}{theme.fg(theme.glyph('h') * max(16, min(64, w - 4)), 'border')}"

    m = _QUOTE_RE.match(line)
    if m:
        bar = theme.fg(theme.glyph("quote") + " ", "gold_lo")
        return f"{indent}{bar}{theme.style(render_inline(m.group(1)), fg='soft', italic=True)}"

    m = _UL_RE.match(line)
    if m:
        pad = m.group(1)
        bullet = theme.fg(theme.glyph("bullet"), "gold")
        return f"{indent}{pad}{bullet} {render_inline(m.group(2))}"

    m = _OL_RE.match(line)
    if m:
        pad = m.group(1)
        num = theme.fg(f"{m.group(2)}.", "cyan", bold=True)
        return f"{indent}{pad}{num} {render_inline(m.group(3))}"

    if not line.strip():
        return ""
    return f"{indent}{render_inline(line)}"


def render_markdown(text: str, width: int | None = None, indent: str = "  ") -> str:
    w = width or theme.term_width()
    lines = text.splitlines()
    out: list[str] = []
    in_code = False
    code_lang = ""
    code_buf: list[str] = []
    for line in lines:
        fm = _FENCE_RE.match(line)
        if fm and not in_code:
            in_code = True
            code_lang = fm.group(1)
            code_buf = []
            continue
        if fm and in_code:
            out.append(render_code_block("\n".join(code_buf), code_lang, width=w, indent=indent))
            in_code = False
            code_lang = ""
            code_buf = []
            continue
        if in_code:
            code_buf.append(line)
        else:
            out.append(render_line(line, width=w, indent=indent))
    if in_code:
        out.append(render_code_block("\n".join(code_buf), code_lang, width=w, indent=indent))
    return "\n".join(out)


class StreamMarkdownRenderer:
    """Progressive Markdown streamer: outputs text line-by-line and highlights code blocks cleanly."""

    def __init__(self, stream=None, indent: str = "  ", width: int | None = None):
        self.stream = stream if stream is not None else sys.stdout
        self.indent = indent
        self.width = width
        self._buf = ""
        self._in_code = False
        self._code_lang = ""
        self._code_buf: list[str] = []
        self._plain_stream = not theme.color_enabled(self.stream)
        self._started = False

    def feed(self, chunk: str) -> None:
        if not chunk:
            return
        if self._plain_stream:
            if not self._started:
                self.stream.write(self.indent)
                self._started = True
            self.stream.write(chunk.replace("\n", "\n" + self.indent))
            self.stream.flush()
            return
        self._buf += chunk
        while "\n" in self._buf:
            line, self._buf = self._buf.split("\n", 1)
            self._emit_line(line)

    def _emit_line(self, line: str) -> None:
        fm = _FENCE_RE.match(line)
        if fm and not self._in_code:
            self._in_code = True
            self._code_lang = fm.group(1)
            self._code_buf = []
            return
        if fm and self._in_code:
            block = render_code_block("\n".join(self._code_buf), self._code_lang,
                                      width=self.width, indent=self.indent)
            self.stream.write(block + "\n")
            self.stream.flush()
            self._in_code = False
            self._code_lang = ""
            self._code_buf = []
            return
        if self._in_code:
            self._code_buf.append(line)
            return
        self.stream.write(render_line(line, width=self.width, indent=self.indent) + "\n")
        self.stream.flush()

    def finish(self) -> None:
        if self._plain_stream:
            self.stream.write("\n")
            self.stream.flush()
            return
        if self._in_code:
            if self._buf:
                self._code_buf.append(self._buf)
                self._buf = ""
            block = render_code_block("\n".join(self._code_buf), self._code_lang,
                                      width=self.width, indent=self.indent)
            self.stream.write(block + "\n")
            self._in_code = False
        elif self._buf:
            self.stream.write(render_line(self._buf, width=self.width, indent=self.indent) + "\n")
            self._buf = ""
        else:
            self.stream.write("\n")
        self.stream.flush()
