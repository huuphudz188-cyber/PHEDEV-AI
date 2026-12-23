"""ManifestParser: decoder for Android binary XML (pure Python, bounds-checked)."""
from __future__ import annotations

import struct
import xml.etree.ElementTree as ET

ANDROID_NS = "http://schemas.android.com/apk/res/android"
KNOWN_IDS = {0x01010003: "name", 0x01010006: "permission", 0x0101000F: "debuggable",
             0x01010010: "exported", 0x0101020C: "minSdkVersion", 0x0101021B: "versionCode",
             0x0101021C: "versionName", 0x01010270: "targetSdkVersion",
             0x01010280: "allowBackup", 0x010104EC: "usesCleartextTraffic"}


def _strings(data: bytes, start: int) -> list[str]:
    header, size = struct.unpack_from("<HI", data, start + 2)
    count, _, flags, strings_start = struct.unpack_from("<IIII", data, start + 8)
    if size > len(data) - start or count > size // 4:
        raise ValueError("corrupt string pool")
    utf8 = bool(flags & 0x100)
    result = []
    for i in range(count):
        pos = start + strings_start + struct.unpack_from("<I", data, start + header + 4 * i)[0]
        if utf8:
            pos += 2 if data[pos] & 0x80 else 1
            length = data[pos]
            if length & 0x80:
                length = ((length & 0x7F) << 8) | data[pos + 1]
                pos += 1
            pos += 1
            result.append(data[pos:pos + length].decode("utf-8", "replace"))
        else:
            length = struct.unpack_from("<H", data, pos)[0]
            pos += 2
            if length & 0x8000:
                length = ((length & 0x7FFF) << 16) | struct.unpack_from("<H", data, pos)[0]
                pos += 2
            result.append(data[pos:pos + 2 * length].decode("utf-16-le", "replace"))
    return result


def parse(data: bytes) -> ET.Element:
    try:
        return _parse(data)
    except (struct.error, IndexError) as exc:
        raise ValueError("truncated or corrupt binary XML") from exc


def _parse(data: bytes) -> ET.Element:
    if len(data) < 8 or struct.unpack_from("<H", data, 0)[0] != 0x0003:
        raise ValueError("not Android binary XML")
    pos, strings, ids = 8, [], []
    root, stack = None, []

    def text(index: int) -> str:
        return strings[index] if 0 <= index < len(strings) else ""

    while pos + 8 <= len(data):
        kind, header, size = struct.unpack_from("<HHI", data, pos)
        if size < 8 or pos + size > len(data):
            raise ValueError("corrupt chunk size")
        if kind == 0x0001:
            strings = _strings(data, pos)
        elif kind == 0x0180:
            ids = list(struct.unpack_from(f"<{(size - header) // 4}I", data, pos + header))
        elif kind == 0x0102:
            body = pos + header
            _, name, start, attr_size, count = struct.unpack_from("<iiHHH", data, body)
            element = ET.Element(text(name))
            for i in range(count):
                at = body + start + i * attr_size
                ns, attr, raw, _, _, value_type, value = struct.unpack_from("<iiiHBBI", data, at)
                key = KNOWN_IDS.get(ids[attr]) if 0 <= attr < len(ids) else None
                key = key or text(attr)
                if raw >= 0:
                    rendered = text(raw)
                elif value_type == 0x12:
                    rendered = "true" if value else "false"
                elif value_type == 0x01:
                    rendered = f"@0x{value:08x}"
                elif value_type == 0x10:
                    rendered = str(value - (1 << 32) if value & 0x80000000 else value)
                else:
                    rendered = f"0x{value:x}"
                prefix = "android:" if text(ns) == ANDROID_NS or (0 <= attr < len(ids)) else ""
                element.set(prefix + key, rendered)
            if stack:
                stack[-1].append(element)
            elif root is None:
                root = element
            stack.append(element)
        elif kind == 0x0103 and stack:
            stack.pop()
        pos += size
    if root is None:
        raise ValueError("binary XML has no elements")
    return root
