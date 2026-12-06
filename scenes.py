# Scene boards: small flat-vector illustrations, one per headline/secondary item.
# Each function draws inside the box (x, y, w, h). Pure stdlib, canvas only.
# Style: 4+ recognizable elements per board, muted news palette.

SKY = (178, 208, 226)
SEA = (46, 110, 148)
SAND = (226, 205, 160)
NAVY = (27, 42, 74)
RED = (192, 57, 43)
GOLD = (212, 160, 60)
GREEN = (46, 134, 84)
GREY = (120, 124, 128)
DARK = (40, 40, 44)
WHITE = (255, 255, 255)


def _sun(c, x, y, r, col=GOLD):
    c.disc(x, y, r, col)
    for k in range(8):
        import math
        a = math.radians(k * 45)
        c.line(int(x + (r + 2) * math.cos(a)), int(y + (r + 2) * math.sin(a)),
               int(x + (r + 7) * math.cos(a)), int(y + (r + 7) * math.sin(a)), col, 2)


def f16(c, x, y, w, h):
    # Strait of Hormuz: sky, sea, jet in side profile diving, drone boat, helicopter
    c.fill_rect(x, y, w, h, SKY)
    c.fill_rect(x, y + int(h * 0.62), w, h - int(h * 0.62), SEA)
    _sun(c, x + int(w * 0.85), y + int(h * 0.18), max(6, h // 12))
    # jet: clear side profile, nose right-down, twin tail
    jx, jy = x + int(w * 0.42), y + int(h * 0.30)
    body = [(jx - 34, jy + 2), (jx - 10, jy - 4), (jx + 18, jy - 2), (jx + 34, jy + 4),
            (jx + 18, jy + 8), (jx - 8, jy + 10), (jx - 30, jy + 8)]
    c.poly(body, (74, 80, 88))
    # canopy
    c.poly([(jx + 2, jy - 3), (jx + 14, jy - 2), (jx + 10, jy + 2), (jx + 2, jy + 1)], (180, 210, 230))
    # swept wing
    c.poly([(jx - 6, jy + 4), (jx + 8, jy + 2), (jx + 2, jy + 18), (jx - 14, jy + 14)], (60, 66, 74))
    # twin tail fins
    c.poly([(jx - 30, jy + 2), (jx - 24, jy - 12), (jx - 18, jy + 2)], (60, 66, 74))
    c.poly([(jx - 26, jy + 4), (jx - 20, jy - 8), (jx - 14, jy + 4)], (60, 66, 74))
    # smoke trail from tail
    for i in range(5):
        c.disc(jx - 38 - i * 9, jy - 14 - i * 2, 4 + i, (225, 225, 225))
    # parachute + pilot below the jet
    px, py = x + int(w * 0.62), y + int(h * 0.48)
    c.poly([(px - 14, py), (px + 14, py), (px, py - 12)], (220, 90, 60))
    c.line(px - 12, py, px - 2, py + 10, (220, 90, 60), 1)
    c.line(px + 12, py, px + 2, py + 10, (220, 90, 60), 1)
    c.disc(px, py + 12, 3, (40, 40, 44))
    # drone boat on the water
    bx, by = x + int(w * 0.55), y + int(h * 0.80)
    c.poly([(bx - 24, by), (bx + 24, by), (bx + 16, by + 9), (bx - 16, by + 9)], (60, 60, 66))
    c.fill_rect(bx - 7, by - 9, 14, 9, (200, 200, 200))
    c.fill_rect(bx - 2, by - 18, 4, 9, (200, 200, 200))
    c.disc(bx - 2, by - 19, 2, RED)
    # rescue helicopter
    hx, hy = x + int(w * 0.18), y + int(h * 0.16)
    c.fill_rect(hx - 15, hy - 5, 30, 10, (150, 40, 32))
    c.fill_rect(hx - 28, hy - 8, 56, 3, (90, 90, 90))
    c.fill_rect(hx + 13, hy - 2, 18, 3, (150, 40, 32))
    c.fill_rect(hx - 4, hy + 5, 3, 8, (90, 90, 90))
    # waves
    for i in range(5):
        wx = x + 6 + i * int(w * 0.18)
        c.line(wx, y + h - 8, wx + 12, y + h - 8, WHITE, 2)


def bitcoin(c, x, y, w, h):
    # Crashing chart: dark board, red down arrow, coin, candles
    c.fill_rect(x, y, w, h, (24, 26, 40))
    # candlesticks falling (clamped inside the frame with margin)
    n = 7
    bw = w // (n + 1)
    top = y + int(h * 0.14)
    step = max(4, int(h * 0.08))
    for i in range(n):
        cx = x + bw * (i + 1) - bw // 2
        ch = int(h * (0.14 + i * 0.045))
        cy = top + i * step
        col = (220, 60, 50) if i > 1 else (80, 180, 100)
        c.fill_rect(cx - 4, cy, 8, ch, col)
        c.vline(cx, cy - 4, ch + 6, col, 1)
    # big down arrow (kept clear of the frame bottom)
    ax, ay = x + int(w * 0.78), y + int(h * 0.26)
    c.poly([(ax - 14, ay), (ax + 14, ay), (ax + 14, ay + 22), (ax + 24, ay + 22),
            (ax, ay + 44), (ax - 24, ay + 22), (ax - 14, ay + 22)], (220, 60, 50))
    # coin
    cx, cy, r = x + int(w * 0.18), y + int(h * 0.72), max(10, h // 5)
    c.disc(cx, cy, r, GOLD)
    c.disc(cx, cy, r - 3, (232, 184, 90))
    c.draw_text_top(cx - 5, cy - r + 4, "B", max(11, r), True, (150, 100, 20))
    c.draw_text_top(x + 6, y + 4, "$42,000", 13, True, (255, 120, 100))


def payrolls(c, x, y, w, h):
    # Jobs report: bar chart going negative, briefcase, factory
    c.fill_rect(x, y, w, h, (238, 240, 244))
    base = y + int(h * 0.62)
    c.hline(x + 6, base, w - 12, (120, 124, 128), 2)
    vals = [0.7, 0.5, 0.35, -0.25, -0.45]
    bw = (w - 24) // len(vals)
    for i, v in enumerate(vals):
        bx = x + 12 + i * bw
        bh = int(abs(v) * h * 0.45)
        col = GREEN if v > 0 else RED
        if v > 0:
            c.fill_rect(bx, base - bh, bw - 6, bh, col)
        else:
            c.fill_rect(bx, base, bw - 6, bh, col)
    # briefcase
    fx, fy = x + int(w * 0.78), y + int(h * 0.78)
    c.fill_rect(fx - 14, fy - 8, 28, 16, (90, 60, 40))
    c.fill_rect(fx - 6, fy - 13, 12, 5, (90, 60, 40))
    c.fill_rect(fx - 14, fy - 1, 28, 2, GOLD)
    # factory silhouette
    c.fill_rect(x + 8, y + int(h * 0.3), 26, 12, (110, 114, 120))
    c.fill_rect(x + 8, y + int(h * 0.18), 5, 14, (110, 114, 120))
    c.fill_rect(x + 17, y + int(h * 0.22), 5, 10, (110, 114, 120))
    c.draw_text_top(x + 6, y + 4, "-6,000", 13, True, RED)


def court(c, x, y, w, h):
    # Courthouse columns + gavel + file
    c.fill_rect(x, y, w, h, (232, 228, 218))
    cx = x + w // 2
    c.poly([(cx - 34, y + 12), (cx + 34, y + 12), (cx, y + 2)], NAVY)
    for i in (-1, 0, 1):
        px = cx + i * 22
        c.fill_rect(px - 3, y + 14, 6, int(h * 0.55), (200, 196, 186))
        c.fill_rect(px - 5, y + 12, 10, 3, NAVY)
    c.fill_rect(cx - 40, y + int(h * 0.72), 80, 4, NAVY)
    # gavel
    gx, gy = x + int(w * 0.82), y + int(h * 0.78)
    c.line(gx - 12, gy - 6, gx + 8, gy + 6, (120, 80, 40), 3)
    c.fill_rect(gx - 14, gy - 10, 10, 6, (120, 80, 40))
    # file folder
    c.fill_rect(x + 6, y + int(h * 0.8), 20, 12, (200, 170, 90))
    c.fill_rect(x + 6, y + int(h * 0.8) - 3, 10, 4, (200, 170, 90))


def kyiv(c, x, y, w, h):
    # Kyiv skyline at night: dome, smoke, damaged building, stars
    c.fill_rect(x, y, w, h, (32, 38, 60))
    for i, (sx, sy) in enumerate([(0.15, 0.2), (0.5, 0.12), (0.85, 0.25), (0.3, 0.08)]):
        c.disc(x + int(w * sx), y + int(h * sy), 2, WHITE)
    # golden dome (St Sophia style)
    dx, dy = x + int(w * 0.3), y + int(h * 0.55)
    c.fill_rect(dx - 10, dy, 20, int(h * 0.3), (220, 200, 160))
    c.disc(dx, dy, 12, GOLD)
    c.fill_rect(dx - 1, dy - 16, 2, 6, GOLD)
    # damaged building with broken top
    bx = x + int(w * 0.62)
    c.fill_rect(bx, y + int(h * 0.35), 26, int(h * 0.5), (120, 116, 110))
    c.poly([(bx, y + int(h * 0.35)), (bx + 12, y + int(h * 0.28)), (bx + 26, y + int(h * 0.35))], (90, 86, 80))
    c.fill_rect(bx + 5, y + int(h * 0.45), 5, 6, (255, 200, 80))
    c.fill_rect(bx + 16, y + int(h * 0.6), 5, 6, (255, 200, 80))
    # smoke
    for i in range(3):
        c.disc(bx + 13 + i * 3, y + int(h * 0.25) - i * 5, 5 + i, (150, 150, 150))
    # explosion flash
    ex, ey = x + int(w * 0.85), y + int(h * 0.75)
    c.disc(ex, ey, 7, (255, 180, 60))
    c.disc(ex, ey, 4, (255, 230, 120))


def nvidia(c, x, y, w, h):
    # Chip + falling chart + eye logo hint
    c.fill_rect(x, y, w, h, (20, 28, 24))
    # chip
    cx, cy = x + w // 2, y + int(h * 0.42)
    s = max(16, h // 3)
    c.fill_rect(cx - s // 2, cy - s // 2, s, s, (30, 90, 60))
    c.rect(cx - s // 2, cy - s // 2, s, s, (118, 200, 80), 2)
    for k in range(4):
        c.fill_rect(cx - s // 2 - 4, cy - s // 2 + 4 + k * 8, 4, 3, (118, 200, 80))
        c.fill_rect(cx + s // 2, cy - s // 2 + 4 + k * 8, 4, 3, (118, 200, 80))
    c.disc(cx, cy, 5, (118, 200, 80))
    # down line
    c.line(x + 8, y + int(h * 0.78), x + int(w * 0.45), y + int(h * 0.88), (220, 60, 50), 2)
    c.line(x + int(w * 0.45), y + int(h * 0.88), x + w - 8, y + int(h * 0.95), (220, 60, 50), 2)
    c.draw_text_top(x + 6, y + 4, "-7.8%", 13, True, (255, 120, 100))


def india(c, x, y, w, h):
    # India Gate + rupee + rate arrow up
    c.fill_rect(x, y, w, h, (250, 232, 200))
    _sun(c, x + int(w * 0.8), y + int(h * 0.22), 9)
    gx, gy = x + int(w * 0.32), y + int(h * 0.35)
    c.fill_rect(gx - 18, gy, 36, int(h * 0.5), (190, 120, 80))
    c.poly([(gx - 22, gy), (gx + 22, gy), (gx, gy - 12)], (190, 120, 80))
    c.fill_rect(gx - 7, gy + 14, 14, int(h * 0.32), (250, 232, 200))
    c.poly([(gx - 7, gy + 14), (gx + 7, gy + 14), (gx, gy + 6)], (190, 120, 80))
    # rupee symbol + up arrow
    c.draw_text_top(x + int(w * 0.62), y + int(h * 0.55), "Rs", 17, True, (30, 90, 50))
    ax, ay = x + int(w * 0.85), y + int(h * 0.75)
    c.line(ax, ay, ax, ay - 18, GREEN, 3)
    c.poly([(ax - 6, ay - 12), (ax + 6, ay - 12), (ax, ay - 20)], GREEN)
    c.draw_text_top(x + 6, y + 4, "6.00%", 13, True, (30, 90, 50))


def sarov(c, x, y, w, h):
    # Nuclear center: dome, cooling tower, blast, radiation trefoil (no-risk = green tick)
    c.fill_rect(x, y, w, h, (228, 232, 236))
    # cooling tower
    tx = x + int(w * 0.25)
    c.poly([(tx - 16, y + int(h * 0.25)), (tx + 16, y + int(h * 0.25)),
            (tx + 10, y + int(h * 0.85)), (tx - 10, y + int(h * 0.85))], (170, 174, 178))
    # dome building
    dx = x + int(w * 0.65)
    c.fill_rect(dx - 16, y + int(h * 0.5), 32, int(h * 0.35), (150, 154, 158))
    c.disc(dx, y + int(h * 0.5), 14, (150, 154, 158))
    # blast cloud
    bx, by = x + int(w * 0.5), y + int(h * 0.28)
    c.disc(bx, by, 10, (255, 170, 60))
    c.disc(bx - 8, by + 4, 7, (255, 200, 100))
    c.disc(bx + 8, by + 4, 7, (255, 200, 100))
    # radiation trefoil, crossed out (no radiation risk)
    tx, ty = x + w - 13, y + 13
    c.disc(tx, ty, 8, (250, 200, 0))
    for k in range(3):
        import math
        a = math.radians(k * 120 - 90)
        c.disc(int(tx + 4 * math.cos(a)), int(ty + 4 * math.sin(a)), 2, (40, 40, 44))
    c.disc(tx, ty, 2, (40, 40, 44))
    c.line(tx - 8, ty + 8, tx + 8, ty - 8, RED, 2)


def tehran(c, x, y, w, h):
    # Tehran: Milad tower, mountains, handshake, flag stripes
    c.fill_rect(x, y, w, h, (214, 228, 238))
    # mountains
    c.poly([(x, y + h), (x + int(w * 0.3), y + int(h * 0.35)), (x + int(w * 0.55), y + h)], (170, 180, 195))
    c.poly([(x + int(w * 0.4), y + h), (x + int(w * 0.7), y + int(h * 0.45)), (x + w, y + h)], (150, 162, 178))
    # Milad tower
    tx = x + int(w * 0.22)
    c.fill_rect(tx - 2, y + int(h * 0.3), 4, int(h * 0.55), (120, 124, 128))
    c.fill_rect(tx - 8, y + int(h * 0.28), 16, 8, (120, 124, 128))
    c.fill_rect(tx - 1, y + int(h * 0.18), 2, 10, (120, 124, 128))
    # handshake: two clasped hands simplified as two overlapping shapes
    hx, hy = x + int(w * 0.68), y + int(h * 0.68)
    c.poly([(hx - 18, hy - 6), (hx - 2, hy - 6), (hx + 2, hy + 6), (hx - 14, hy + 6)], (200, 150, 110))
    c.poly([(hx + 18, hy + 6), (hx + 2, hy + 6), (hx - 2, hy - 6), (hx + 14, hy - 6)], (180, 130, 95))
    # flag stripes
    c.fill_rect(x + 6, y + 6, 18, 4, GREEN)
    c.fill_rect(x + 6, y + 11, 18, 4, WHITE)
    c.fill_rect(x + 6, y + 16, 18, 4, RED)


def nasdaq(c, x, y, w, h):
    # Stock screen: red down candles, AI chip, percentage
    c.fill_rect(x, y, w, h, (28, 32, 48))
    for i in range(6):
        cx = x + 10 + i * ((w - 20) // 6)
        ch = int(h * (0.15 + i * 0.08))
        cy = y + int(h * 0.2) + i * int(h * 0.06)
        c.fill_rect(cx, cy, 8, ch, (220, 60, 50))
        c.vline(cx + 4, cy - 5, ch + 10, (220, 60, 50), 1)
    c.line(x + 8, y + int(h * 0.25), x + w - 8, y + int(h * 0.8), (255, 120, 100), 2)
    c.draw_text_top(x + 6, y + 4, "-2.4%", 13, True, (255, 120, 100))
    # AI chip small
    c.fill_rect(x + w - 26, y + h - 20, 18, 12, (118, 200, 80))
    c.draw_text_top(x + w - 24, y + h - 19, "AI", 11, True, (20, 28, 24))


def hongkong(c, x, y, w, h):
    # Hong Kong skyline + bauhinia + scales of justice
    c.fill_rect(x, y, w, h, (200, 214, 228))
    # skyline
    heights = [0.4, 0.55, 0.35, 0.6, 0.45]
    bw = (w - 12) // len(heights)
    for i, hh in enumerate(heights):
        bx = x + 6 + i * bw
        bh = int(h * hh)
        c.fill_rect(bx, y + h - bh - 12, bw - 3, bh, (70, 84, 104))
        for wy in range(3):
            c.fill_rect(bx + 3, y + h - bh - 6 + wy * 8, 3, 4, (255, 220, 120))
    # bauhinia flower
    fx, fy = x + int(w * 0.8), y + int(h * 0.22)
    for k in range(5):
        import math
        a = math.radians(k * 72)
        c.disc(int(fx + 7 * math.cos(a)), int(fy + 7 * math.sin(a)), 4, (200, 90, 140))
    c.disc(fx, fy, 3, GOLD)
    # scales
    sx, sy = x + int(w * 0.2), y + int(h * 0.2)
    c.vline(sx, sy - 6, 16, NAVY, 2)
    c.hline(sx - 10, sy - 6, 20, NAVY, 2)
    c.disc(sx - 10, sy + 4, 4, NAVY)
    c.disc(sx + 10, sy + 4, 4, NAVY)


def g20(c, x, y, w, h):
    # Summit: flags row + round table + globe
    c.fill_rect(x, y, w, h, (238, 236, 228))
    flags = [(200, 40, 40), (40, 80, 160), (60, 140, 80), (220, 170, 60), (160, 50, 90)]
    fw = (w - 16) // len(flags)
    for i, col in enumerate(flags):
        fx = x + 8 + i * fw
        c.fill_rect(fx, y + 8, 3, 16, (120, 120, 120))
        c.fill_rect(fx + 3, y + 8, fw - 8, 9, col)
    # round table
    tx, ty = x + w // 2, y + int(h * 0.62)
    c.poly([(tx - 30, ty), (tx + 30, ty), (tx + 22, ty + 12), (tx - 22, ty + 12)], (150, 110, 70))
    for i in range(5):
        px = tx - 24 + i * 12
        c.disc(px, ty - 6, 4, (90, 100, 120))
    # globe
    gx, gy = x + int(w * 0.82), y + int(h * 0.78)
    c.disc(gx, gy, 10, SEA)
    c.line(gx - 10, gy, gx + 10, gy, WHITE, 1)
    c.line(gx, gy - 10, gx, gy + 10, WHITE, 1)


def seoul(c, x, y, w, h):
    # Seoul: Gwanghwamun gate + drone + scales
    c.fill_rect(x, y, w, h, (220, 226, 238))
    # gate
    gx = x + int(w * 0.3)
    c.fill_rect(gx - 20, y + int(h * 0.45), 40, int(h * 0.4), (170, 60, 50))
    c.poly([(gx - 26, y + int(h * 0.45)), (gx + 26, y + int(h * 0.45)), (gx, y + int(h * 0.3))], (60, 70, 90))
    c.fill_rect(gx - 8, y + int(h * 0.62), 16, int(h * 0.23), (240, 236, 228))
    # drone with 4 rotors
    dx, dy = x + int(w * 0.72), y + int(h * 0.25)
    c.fill_rect(dx - 8, dy - 4, 16, 8, (80, 84, 88))
    for ox, oy in ((-12, -8), (12, -8), (-12, 8), (12, 8)):
        c.hline(dx + ox - 6, dy + oy, 12, (120, 124, 128), 2)
    c.line(dx - 8, dy, dx + 8, dy, (120, 124, 128), 1)
    # down arrow (term cut)
    ax, ay = x + int(w * 0.85), y + int(h * 0.7)
    c.line(ax, ay - 14, ax, ay + 6, RED, 3)
    c.poly([(ax - 6, ay), (ax + 6, ay), (ax, ay + 10)], RED)
    c.draw_text_top(x + 6, y + 4, "30→23", 13, True, RED)


def scotus(c, x, y, w, h):
    # Supreme Court columns + flag + gavel (execution: dark band + scales)
    c.fill_rect(x, y, w, h, (226, 222, 210))
    cx = x + w // 2
    c.poly([(cx - 30, y + 10), (cx + 30, y + 10), (cx, y + 2)], NAVY)
    for i in (-1, 0, 1):
        px = cx + i * 20
        c.fill_rect(px - 3, y + 12, 6, int(h * 0.5), (198, 194, 182))
    c.fill_rect(cx - 36, y + int(h * 0.66), 72, 4, NAVY)
    # flag
    c.fill_rect(x + 6, y + 8, 16, 10, (180, 40, 40))
    c.fill_rect(x + 6, y + 8, 7, 5, NAVY)
    # gavel + "1961" marker (top right, clear of the flag)
    gx, gy = x + int(w * 0.8), y + int(h * 0.8)
    c.line(gx - 10, gy - 5, gx + 8, gy + 5, (120, 80, 40), 3)
    c.fill_rect(gx - 12, gy - 9, 9, 5, (120, 80, 40))
    c.draw_text_top(x + w - 30, y + 4, "1961", 11, True, NAVY)


def gaza(c, x, y, w, h):
    # Flooded camp: tents in water, rain, waves
    c.fill_rect(x, y, w, h, (190, 205, 218))
    # rain streaks
    for i in range(6):
        rx = x + 8 + i * int(w * 0.15)
        c.line(rx, y + 6, rx - 4, y + 16, (140, 160, 180), 2)
    # tents half-submerged
    for i, tx in enumerate((0.2, 0.5, 0.8)):
        bx = x + int(w * tx)
        by = y + int(h * 0.55)
        c.poly([(bx - 16, by), (bx + 16, by), (bx, by - 16)], (230, 225, 210) if i % 2 == 0 else (200, 190, 170))
        c.fill_rect(bx - 16, by, 32, 4, (120, 100, 80))
    # water
    c.fill_rect(x, y + int(h * 0.62), w, h - int(h * 0.62), (70, 120, 160))
    for i in range(4):
        wx = x + 6 + i * int(w * 0.22)
        c.line(wx, y + int(h * 0.72), wx + 12, y + int(h * 0.72), WHITE, 2)
        c.line(wx + 4, y + int(h * 0.85), wx + 16, y + int(h * 0.85), WHITE, 2)
    # umbrella
    ux, uy = x + int(w * 0.5), y + int(h * 0.3)
    c.poly([(ux - 12, uy), (ux + 12, uy), (ux, uy - 8)], RED)


SCENES = {
    "f16": f16, "bitcoin": bitcoin, "payrolls": payrolls, "court": court,
    "kyiv": kyiv, "nvidia": nvidia, "india": india, "sarov": sarov,
    "tehran": tehran, "nasdaq": nasdaq, "hongkong": hongkong, "g20": g20,
    "seoul": seoul, "scotus": scotus, "gaza": gaza,
}
