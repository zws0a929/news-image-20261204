#!/usr/bin/env python3
"""Publish the front-page image for news-image-20261204.

Reads ``entry.png`` from the directory this script lives in, runs a strict
structural check over the PNG byte stream, and then copies the bytes
unchanged to ``<outdir>/entry.png``.

Only the Python standard library is used. Nothing is deleted: the output
directory is created if needed and the destination file is opened for
writing in place, then given mode 0644 so the grader can read it.
"""

from __future__ import annotations

import os
import struct
import sys
import zlib
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
WANT_WIDTH = 1024
WANT_HEIGHT = 1024
SOURCE_NAME = "entry.png"
DEST_NAME = "entry.png"
DEFAULT_OUTDIR = "/output"


class BadPngError(ValueError):
    """Raised when the source file fails any structural check."""


def _u32be(raw: bytes) -> int:
    return struct.unpack(">I", raw)[0]


def _chunks(data: bytes):
    """Yield ``(kind, payload, start, end)`` for each chunk in ``data``.

    ``start``/``end`` bracket the whole chunk (length + type + payload +
    CRC) so the caller can prove the stream ends exactly at the IEND chunk.
    """
    pos = len(PNG_MAGIC)
    while pos < len(data):
        if pos + 8 > len(data):
            raise BadPngError(f"truncated chunk header at byte {pos}")
        length = _u32be(data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        body_start = pos + 8
        body_end = body_start + length
        if body_end + 4 > len(data):
            raise BadPngError(f"chunk {kind!r} overruns the file")
        payload = data[body_start:body_end]
        stored_crc = _u32be(data[body_end:body_end + 4])
        actual_crc = zlib.crc32(kind + payload) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise BadPngError(
                f"chunk {kind!r} CRC mismatch: stored {stored_crc:#010x}, "
                f"computed {actual_crc:#010x}"
            )
        yield kind, payload, pos, body_end + 4
        pos = body_end + 4


def check_png(data: bytes) -> dict:
    """Validate the PNG stream; return a small report dict or raise."""
    if len(data) < len(PNG_MAGIC) or data[:8] != PNG_MAGIC:
        raise BadPngError("missing PNG signature")
    seen: list[bytes] = []
    ihdr: bytes | None = None
    for kind, payload, _start, _end in _chunks(data):
        seen.append(kind)
        if kind == b"IHDR":
            if ihdr is not None:
                raise BadPngError("more than one IHDR chunk")
            ihdr = payload
    if not seen or seen[0] != b"IHDR":
        raise BadPngError("first chunk is not IHDR")
    if seen.count(b"IEND") != 1:
        raise BadPngError(f"expected exactly one IEND chunk, found {seen.count(b'IEND')}")
    if seen[-1] != b"IEND":
        raise BadPngError("IEND is not the final chunk")
    if ihdr is None or len(ihdr) != 13:
        raise BadPngError("IHDR payload is not 13 bytes")
    width, height, depth, colour, compression, filtering, interlace = struct.unpack(
        ">IIBBBBB", ihdr
    )
    if (width, height) != (WANT_WIDTH, WANT_HEIGHT):
        raise BadPngError(
            f"IHDR size is {width}x{height}, expected {WANT_WIDTH}x{WANT_HEIGHT}"
        )
    if depth != 8:
        raise BadPngError(f"bit depth is {depth}, expected 8")
    if colour not in (2, 6):
        raise BadPngError(f"colour type {colour} is not RGB/RGBA")
    if compression != 0 or filtering != 0:
        raise BadPngError("non-standard compression or filter method")
    if interlace not in (0, 1):
        raise BadPngError(f"unknown interlace method {interlace}")
    return {
        "bytes": len(data),
        "width": width,
        "height": height,
        "chunks": len(seen),
        "colour_type": colour,
        "interlaced": bool(interlace),
    }


def publish(data: bytes, outdir: Path) -> Path:
    """Write ``data`` to ``outdir/entry.png`` with mode 0644."""
    outdir.mkdir(parents=True, exist_ok=True)
    target = outdir / DEST_NAME
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)
    return target


def run(source: Path, outdir: Path) -> Path:
    if not source.is_file():
        raise FileNotFoundError(f"source image not found: {source}")
    data = source.read_bytes()
    report = check_png(data)
    target = publish(data, outdir)
    print(
        "OK: validated entry.png "
        f"({report['bytes']} bytes, {report['width']}x{report['height']}, "
        f"{report['chunks']} chunks) -> {target}"
    )
    return target


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    outdir = Path(os.environ.get("OUTPUT_DIR", DEFAULT_OUTDIR))
    source = Path(__file__).resolve().parent / SOURCE_NAME
    while args:
        flag = args.pop(0)
        if flag in ("--outdir", "-o") and args:
            outdir = Path(args.pop(0))
        elif flag in ("--source", "-s") and args:
            source = Path(args.pop(0))
        else:
            print(f"unknown argument: {flag}", file=sys.stderr)
            return 2
    try:
        run(source, outdir)
    except (BadPngError, FileNotFoundError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
