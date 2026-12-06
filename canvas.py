# Pure-stdlib canvas: RGB buffer, shapes, grayscale-AA text, PNG out.
# Glyph bitmaps are read once at import from fontdata.bin (binary data file
# generated locally by gen_font.py); no PIL, no system fonts at run time.
import os
import struct
import zlib


def _load_glyphs():
    """Read fontdata.bin (magic MUF1, then records) into the GLYPHS dict.

    GLYPHS[(size, bold, codepoint)] = (w, h, advance, dx, dy, raw_2bit_pixels)
    Pixel values: 2 bits each, 0=bg, 3=full ink. dx/dy: ink bbox offset from
    pen origin.
    """
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontdata.bin")
    glyphs = {}
    with open(path, "rb") as f:
        data = f.read()
    if data[:4] != b"MUF1":
        raise ValueError("bad fontdata.bin magic")
    i = 4
    while i < len(data):
        size, bold, cp, w, h, adv, dx, dy, n = struct.unpack_from(">BBHBBBbbH", data, i)
        i += 11
        glyphs[(size, bold, cp)] = (w, h, adv, dx, dy, data[i:i + n])
        i += n
    return glyphs


GLYPHS = _load_glyphs()


def _crc(data):
    return zlib.crc32(data) & 0xFFFFFFFF


def _chunk(typ, data):
    c = struct.pack(">I", len(data)) + typ + data
    return c + struct.pack(">I", _crc(typ + data))


class Canvas:
    def __init__(self, w, h, bg=(255, 255, 255)):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        self.fill_rect(0, 0, w, h, bg)

    # ---- pixels ---------------------------------------------------------
    def _i(self, x, y):
        return (y * self.w + x) * 3

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = self._i(x, y)
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def blend(self, x, y, c, a):
        """Blend color c over the pixel with alpha a in 0..255."""
        if a <= 0 or not (0 <= x < self.w and 0 <= y < self.h):
            return
        i = self._i(x, y)
        if a >= 255:
            self.px[i], self.px[i + 1], self.px[i + 2] = c
            return
        inv = 255 - a
        self.px[i] = (c[0] * a + self.px[i] * inv) // 255
        self.px[i + 1] = (c[1] * a + self.px[i + 1] * inv) // 255
        self.px[i + 2] = (c[2] * a + self.px[i + 2] * inv) // 255

    # ---- shapes ---------------------------------------------------------
    def fill_rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            i = self._i(x0, yy)
            for xx in range(x0, x1):
                self.px[i], self.px[i + 1], self.px[i + 2] = c
                i += 3

    def rect(self, x, y, w, h, c, lw=1):
        self.fill_rect(x, y, w, lw, c)
        self.fill_rect(x, y + h - lw, w, lw, c)
        self.fill_rect(x, y, lw, h, c)
        self.fill_rect(x + w - lw, y, lw, h, c)

    def hline(self, x, y, w, c, lw=1):
        self.fill_rect(x, y, w, lw, c)

    def vline(self, x, y, h, c, lw=1):
        self.fill_rect(x, y, lw, h, c)

    def line(self, x0, y0, x1, y1, c, lw=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            if lw <= 1:
                self.set(x0, y0, c)
            else:
                self.fill_rect(x0 - lw // 2, y0 - lw // 2, lw, lw, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c, fill=True):
        if fill:
            for yy in range(cy - r, cy + r + 1):
                dx = int((r * r - (yy - cy) ** 2) ** 0.5) if abs(yy - cy) <= r else 0
                self.fill_rect(cx - dx, yy, dx * 2 + 1, 1, c)
        else:
            import math
            for a in range(0, 360, 2):
                t = math.radians(a)
                self.set(int(cx + r * math.cos(t)), int(cy + r * math.sin(t)), c)

    def disc(self, cx, cy, r, c):
        self.circle(cx, cy, r, c, fill=True)

    def poly(self, pts, c):
        """Scanline fill of a simple polygon."""
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        for y in range(max(0, min(ys)), min(self.h, max(ys) + 1)):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.fill_rect(int(xs[k]), y, int(xs[k + 1]) - int(xs[k]) + 1, 1, c)

    def rounded_rect(self, x, y, w, h, r, c):
        self.fill_rect(x + r, y, w - 2 * r, h, c)
        self.fill_rect(x, y + r, w, h - 2 * r, c)
        for cx, cy in ((x + r, y + r), (x + w - r - 1, y + r),
                       (x + r, y + h - r - 1), (x + w - r - 1, y + h - r - 1)):
            self.circle(cx, cy, r, c, fill=True)

    # ---- text -----------------------------------------------------------
    def _glyph(self, size, bold, ch):
        g = GLYPHS.get((size, 1 if bold else 0, ord(ch)))
        return g

    def text_width(self, s, size, bold=False):
        w = 0
        for ch in s:
            g = self._glyph(size, bold, ch)
            if g is None:
                # whitespace fallback: space advance
                g2 = self._glyph(size, bold, " ")
                w += g2[2] if g2 else size // 3
            else:
                w += g[2]
        return w

    def draw_text(self, x, y, s, size, bold=False, color=(0, 0, 0)):
        """Draw text with baseline at y (y = top of em box + ascent)."""
        pen = x
        for ch in s:
            g = self._glyph(size, bold, ch)
            if g is None:
                g2 = self._glyph(size, bold, " ")
                pen += g2[2] if g2 else size // 3
                continue
            w, h, adv, dx, dy, raw = g
            if w and h:
                # unpack 2-bit pixels
                idx = 0
                bitpos = 0
                cur = 0
                for yy in range(h):
                    for xx in range(w):
                        if bitpos == 0:
                            cur = raw[idx]
                            idx += 1
                            bitpos = 4
                        bitpos -= 1
                        q = (cur >> (bitpos * 2)) & 3
                        if q:
                            a = (q * 255) // 3
                            self.blend(pen + dx + xx, y + dy + yy, color, a)
            pen += adv
        return pen

    def draw_text_top(self, x, y, s, size, bold=False, color=(0, 0, 0)):
        """Draw text with y = top of the line (ascender line). PIL renders
        with anchor 'la', so the ascender line is the natural top."""
        return self.draw_text(x, y, s, size, bold, color)

    def wrap(self, s, size, bold, max_w):
        """Greedy word wrap; returns list of lines."""
        words = s.split(" ")
        lines = []
        cur = ""
        for wd in words:
            trial = (cur + " " + wd).strip()
            if self.text_width(trial, size, bold) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        return lines

    # ---- PNG ------------------------------------------------------------
    def to_png(self):
        raw = bytearray()
        for y in range(self.h):
            raw.append(0)
            raw += self.px[y * self.w * 3:(y + 1) * self.w * 3]
        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)
        return (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
                + _chunk(b"IDAT", zlib.compress(bytes(raw), 6))
                + _chunk(b"IEND", b""))
