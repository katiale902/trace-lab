"""Synthetic ELF header metadata only; no loader, execution, or external files."""
import struct
import hashlib

def inspect_header(data: bytes) -> dict:
    if not isinstance(data, bytes) or not 16 <= len(data) <= 4096:
        raise ValueError("Expected 16–4096 synthetic bytes")
    if data[:4] != b"\x7fELF" or data[4] not in (1, 2) or data[5] not in (1, 2) or data[6] != 1:
        raise ValueError("Invalid identification")
    bits = 32 if data[4] == 1 else 64
    endian = "<" if data[5] == 1 else ">"
    layout = endian + ("HHIIIIIHHHHHH" if bits == 32 else "HHIQQQIHHHHHH")
    size = 16 + struct.calcsize(layout)
    if len(data) < size:
        raise ValueError("Truncated header")
    kind, machine, version, entry, phoff, shoff, flags, ehsize, *_ = struct.unpack_from(layout, data, 16)
    if version != 1 or ehsize != size:
        raise ValueError("Invalid header version or declared size")
    return {"bits": bits, "byte_order": "little" if endian == "<" else "big",
            "type": kind, "machine": machine, "entry": hex(entry), "header_size": ehsize,
            "sha256": hashlib.sha256(data).hexdigest()}

def fixture(bits=64, byte_order="little"):
    """Construct header-only fictional bytes; no executable body or tables."""
    if bits not in (32, 64) or byte_order not in ("little", "big"):
        raise ValueError("Unsupported fixture format")
    endian = "<" if byte_order == "little" else ">"
    ident = b"\x7fELF" + bytes([1 if bits == 32 else 2, 1 if endian == "<" else 2, 1]) + bytes(9)
    layout = endian + ("HHIIIIIHHHHHH" if bits == 32 else "HHIQQQIHHHHHH")
    return ident + struct.pack(layout, 1, 3 if bits == 32 else 62, 1, 0, 0, 0, 0, 16 + struct.calcsize(layout), 0, 0, 0, 0, 0)

if __name__ == "__main__":
    import json
    print(json.dumps([inspect_header(fixture(bits, order)) for bits in (32, 64) for order in ("little", "big")], indent=2))
