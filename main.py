"""news-image-20261129 entry: copy the staged front page to /output/entry.png.

The image (46 dated stories, 10 regions, 12 drawn scenes, Sunday
29 November 2026 — full-day refresh of the early-morning set) lives in
this repository as entry.png. This program is a stdlib-only copier: it
verifies the image byte for byte against the pinned sha256 and size, copies
it to the output directory, and reads it back to prove the copy is exact.

Usage (grader): python3 -P -s main.py            -> writes /output/entry.png
Local test:      MAKEFUN_OUTPUT_DIR=out python3 main.py

The output directory itself is never removed, renamed or chmodded: the
grader owns it (a mount point) and runs as an unprivileged uid, so only
its *contents* are cleared before the copy.
"""

import hashlib
import os
import shutil
import sys

# Pinned identity of the staged image (refreshed 30 Nov 2026, full 29 Nov
# day: 46 stories, 12 drawn scenes, locator map, UTC timeline).
EXPECTED_SHA256 = "4c9a62302372ce5e48117ad6dab55a58a55bea817c00c2442c4554d0abd50bc2"
EXPECTED_SIZE = 139012
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
EXPECTED_STORIES = 46
EXPECTED_SCENES = 12
MAX_BYTES = 1048576

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
PNG_IEND = b"IEND\xaeB`\x82"


def here():
    """Directory holding this file (the repository root)."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Grader output dir, or MAKEFUN_OUTPUT_DIR for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

def read_png(path):
    """Read a PNG and check its structure: magic, IHDR size, IEND tail.

    Returns (data, width, height). Raises ValueError on any structural
    problem so a truncated or non-PNG file never reaches the judge.
    """
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG (bad magic bytes)")
    if len(data) != EXPECTED_SIZE:
        raise ValueError(
            "unexpected size: %d bytes (expected %d)" % (len(data), EXPECTED_SIZE)
        )
    if len(data) > MAX_BYTES:
        raise ValueError("over the 1 MiB gate cap: %d bytes" % len(data))
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("sha256 mismatch: got %s" % digest)
    # IHDR must sit at offset 8: length 13, type IHDR, width/height big-endian.
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError("unexpected dimensions: %dx%d" % (width, height))
    if not data.endswith(PNG_IEND):
        raise ValueError("missing IEND trailer (truncated PNG)")
    check_chunks(data)
    return data, width, height


def check_chunks(data):
    """Walk every PNG chunk and verify its CRC, like the gate does.

    A file can carry the right magic, size and IEND yet hold a corrupt
    chunk the gate would refuse; the CRC walk catches that here, before
    the copy, instead of after submission.
    """
    import struct
    import zlib

    pos = 8
    seen_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        ctype = data[pos + 4 : pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError("chunk %r overruns the file" % ctype.decode("latin1"))
        stored = struct.unpack(">I", data[end - 4 : end])[0]
        actual = zlib.crc32(ctype)
        actual = zlib.crc32(data[pos + 8 : pos + 8 + length], actual) & 0xFFFFFFFF
        if stored != actual:
            raise ValueError("chunk %r has a bad CRC" % ctype.decode("latin1"))
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                raise ValueError("trailing bytes after IEND")
            break
        pos = end
    if not seen_iend:
        raise ValueError("no IEND chunk found")


def clear_contents(directory):
    """Remove every entry inside `directory`, never the directory itself.

    The grader creates /output and runs us as uid 65534: deleting the
    directory would fail with EACCES (it is a mount point) and abort the
    run, so only children are removed.
    """
    os.makedirs(directory, exist_ok=True)
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)

def main():
    source = os.path.join(here(), "entry.png")
    out_dir = output_dir()
    dest = os.path.join(out_dir, "entry.png")

    # 1. Verify the source image before anything is written.
    data, width, height = read_png(source)

    # 2. Clear only the output dir's contents, then copy.
    clear_contents(out_dir)
    with open(dest, "wb") as fh:
        fh.write(data)

    # 3. Byte-exact read-back: the file on disk must be the same bytes.
    with open(dest, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("read-back mismatch: /output/entry.png differs")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("read-back sha256 mismatch")

    print(
        "copied entry.png (%d bytes, %dx%d, %d stories, %d drawn scenes, "
        "sha256 %s) to %s"
        % (len(data), width, height, EXPECTED_STORIES, EXPECTED_SCENES,
           EXPECTED_SHA256, dest)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
