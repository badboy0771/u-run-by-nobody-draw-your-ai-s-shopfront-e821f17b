"""Write the BRIGHT IDEA LAMPS shopfront to /output/entry.png.

The picture (entry.png, beside this file) is one portrait 600x800
drawing of a lamp shop whose building is itself a giant glowing
lightbulb: glass dome with pendant and table lamps on a shelf, a lit
filament coil at its heart, the shop name BRIGHT IDEA LAMP SHOP on a
red sign across the bulb's neck, and the number 42 on the door set
into the teal screw base, standing on a night pavement with crates
of spare bulbs. This program copies that image out, checking it is a
whole PNG of exactly 600x800 within the gate's 1 MiB cap first.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"
MAX_BYTES = 1024 * 1024
WANT = (600, 800)


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if b"IEND" not in data[-16:]:
        raise SystemExit("entry.png is truncated (no IEND)")
    return width, height


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()
    width, height = png_size(data)
    if (width, height) != WANT:
        raise SystemExit("shopfront is %dx%d, want 600x800" % (width, height))
    if len(data) > MAX_BYTES:
        raise SystemExit("shopfront is %d bytes, over the 1 MiB cap" % len(data))
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as fh:
        fh.write(data)
    os.chmod(DST, 0o644)
    print("BRIGHT IDEA LAMPS No.42: wrote %s (%dx%d, %d bytes)"
          % (DST, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
