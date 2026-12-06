#!/usr/bin/env python3
"""Generate fontdata.bin: pre-rendered grayscale glyph bitmaps.

Runs locally only (uses PIL + system fonts). The submission entry program
(main.py) is pure stdlib and only reads fontdata.bin — it never touches PIL
or the filesystem fonts.

Glyphs are quantized to 4 gray levels (2 bits/px), packed into bytes, so the
data file stays small. Each glyph stores its bitmap bbox, advance width, and
bearing offsets, enough for a tiny text renderer with sub-pixel-free
grayscale antialiasing.

Binary format: magic b'MUF1', then one record per glyph:
  size(1B) bold(1B) codepoint(2B BE) w(1B) h(1B) advance(1B)
  dx(1B signed) dy(1B signed) pixlen(2B BE) pixels(pixlen bytes)
"""
import io
import os
import struct
import sys

from PIL import Image, ImageDraw, ImageFont

LIB_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
LIB_SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

SIZES = [46, 38, 32, 27, 23, 20, 17, 15, 14, 13, 11, 10]

# ASCII printable + the extra punctuation/symbols the layout uses.
CHARS = "".join(chr(c) for c in range(32, 127))
CHARS += "—–''""•×▲▼●◆★…°±≈→←↑↓✓✕§\u00a0"

# Symbols that Liberation lacks -> render from DejaVu.
DEJAVU_ONLY = set("▲▼●◆★✓✕§≈→←↑↓")


def load(size, bold, dejavu=False):
    path = (DEJAVU_BOLD if bold else DEJAVU) if dejavu else (LIB_SANS_BOLD if bold else LIB_SANS)
    return ImageFont.truetype(path, size)


def render_glyph(font, ch):
    """Return (w, h, adv, dx, dy, packed_bytes) or None for space/empty."""
    # advance width
    adv = int(round(font.getlength(ch)))
    if ch == " ":
        return (0, 0, adv, 0, 0, b"")
    # render on a padded canvas, then crop to the ink bbox
    pad = 4
    tmp = Image.new("L", (adv + 2 * pad + 8, font.size * 2 + 8), 0)
    d = ImageDraw.Draw(tmp)
    d.text((pad, pad), ch, font=font, fill=255)
    bbox = tmp.getbbox()
    if bbox is None:
        return None
    x0, y0, x1, y1 = bbox
    w, h = x1 - x0, y1 - y0
    # dx,dy: offset of ink bbox relative to the pen origin (pad,pad + ascent)
    ascent, descent = font.getmetrics()
    dx = x0 - pad
    dy = y0 - pad  # y from top of em box (ascent starts at 0)
    px = tmp.crop(bbox).load()
    # quantize to 2 bits per pixel, pack 4 px per byte
    out = bytearray()
    cur = 0
    n = 0
    for y in range(h):
        for x in range(w):
            v = px[x, y]
            q = 0 if v < 32 else (1 if v < 96 else (2 if v < 192 else 3))
            cur = (cur << 2) | q
            n += 1
            if n == 4:
                out.append(cur)
                cur = 0
                n = 0
    if n:
        out.append(cur << (2 * (4 - n)))
    return (w, h, adv, dx, dy, bytes(out))


def main():
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontdata.bin")
    glyphs = {}
    missing = []
    for size in SIZES:
        for bold in (False, True):
            for ch in CHARS:
                dejavu = ch in DEJAVU_ONLY
                font = load(size, bold, dejavu)
                g = render_glyph(font, ch)
                if g is None:
                    if ch != " ":
                        missing.append((size, bold, ch))
                    continue
                w, h, adv, dx, dy, packed = g
                key = (size, 1 if bold else 0, ord(ch))
                glyphs[key] = (w, h, adv, dx, dy, packed)
    with open(out_path, "wb") as f:
        f.write(b"MUF1")
        for key in sorted(glyphs):
            size, bold, cp = key
            w, h, adv, dx, dy, packed = glyphs[key]
            f.write(struct.pack(">BBHBBBbbH", size, bold, cp, w, h, adv, dx, dy, len(packed)))
            f.write(packed)
    print(f"wrote {out_path}: {len(glyphs)} glyphs, {os.path.getsize(out_path)} bytes")
    if missing:
        print("missing:", missing[:20])


if __name__ == "__main__":
    main()
