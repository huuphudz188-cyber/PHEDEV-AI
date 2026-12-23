"""DexAnalyzer: class and method tables from classes*.dex (pure Python)."""
from __future__ import annotations

import struct


def _string(data: bytes, offset: int) -> str:
    while data[offset] & 0x80:
        offset += 1
    offset += 1
    end = data.index(b"\0", offset)
    return data[offset:end].decode("utf-8", "replace")


def _java_name(descriptor: str) -> str:
    return descriptor[1:-1].replace("/", ".") if descriptor.startswith("L") else descriptor


def parse(data: bytes) -> dict:
    """Return {"classes": {name: [methods defined or referenced on it]}, ...}."""
    if len(data) < 0x70 or data[:4] != b"dex\n":
        raise ValueError("not a DEX file")
    try:
        (n_str, o_str, n_type, o_type, _, _, _, _, n_meth, o_meth, n_class,
         o_class) = struct.unpack_from("<12I", data, 0x38)
        for count, offset, width in ((n_str, o_str, 4), (n_type, o_type, 4),
                                     (n_meth, o_meth, 8), (n_class, o_class, 32)):
            if offset + count * width > len(data):
                raise ValueError("DEX table outside the file")
        strings = [_string(data, struct.unpack_from("<I", data, o_str + 4 * i)[0])
                   for i in range(n_str)]
        types = [strings[struct.unpack_from("<I", data, o_type + 4 * i)[0]]
                 for i in range(n_type)]
        classes = {_java_name(types[struct.unpack_from("<I", data, o_class + 32 * i)[0]]): []
                   for i in range(n_class)}
        for i in range(n_meth):
            owner, _, name = struct.unpack_from("<HHI", data, o_meth + 8 * i)
            cls = _java_name(types[owner])
            if cls in classes:
                classes[cls].append(strings[name])
    except (struct.error, IndexError) as exc:
        raise ValueError("truncated or corrupt DEX") from exc
    return {"classes": classes, "strings": n_str, "method_refs": n_meth}
