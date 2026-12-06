#!/usr/bin/env python3
"""Entry program: draws the Dec 5, 2026 world-news summary, 1024x1024 PNG.
Pure standard library. No network, no time, no randomness (deterministic:
two runs write identical bytes). Reads only the sibling modules.
Writes to $MAKEFUN_OUTPUT_DIR/entry.png, else /output/entry.png, else
./out/entry.png (local fallback).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from canvas import Canvas  # noqa: E402
import newsdata as N  # noqa: E402
import scenes  # noqa: E402

W, H = 1024, 1024
MARGIN = 14
CW = W - 2 * MARGIN  # 996

NAVY = (27, 42, 74)
NAVY2 = (38, 56, 96)
PAPER = (247, 243, 234)
INK = (28, 28, 32)
MUTED = (96, 100, 108)
RULE = (200, 198, 190)
RED = (192, 57, 43)
GREEN = (46, 134, 84)
AMBER = (176, 124, 20)
TAGCOL = {"OFFICIAL": GREEN, "REPORTED": AMBER, "CLAIM": RED}
REGION_COL = {"NA": (52, 96, 168), "EU": (96, 130, 180), "ME": (192, 90, 50),
              "ASIA": (46, 134, 84), "AF": (212, 160, 60), "LATAM": (150, 90, 150),
              "GLOBAL": (120, 124, 128)}


def tag_badge(c, x, y, tag):
    col = TAGCOL[tag]
    w = c.text_width(tag, 11, True) + 10
    c.rounded_rect(x, y, w, 14, 3, col)
    c.draw_text_top(x + 5, y + 1, tag, 11, True, (255, 255, 255))
    return w


def date_chip(c, x, y, date):
    w = c.text_width(date, 11, False) + 8
    c.draw_text_top(x, y + 1, date, 11, False, MUTED)
    return w


def headline_block(c, x, y, w, h, item, title_size, sub_size, scene_w, colors):
    INK = colors["ink"]
    # scene board
    c.fill_rect(x, y, scene_w, h, (230, 230, 228))
    c.rect(x, y, scene_w, h, colors["rule"], 1)
    scenes.SCENES[item["scene"]](c, x + 2, y + 2, scene_w - 4, h - 4)
    tx = x + scene_w + 12
    tw = w - scene_w - 12
    # tag + date row
    bw = tag_badge(c, tx, y + 2, item["tag"])
    date_chip(c, tx + bw + 8, y + 2, item["date"])
    # title
    lines = c.wrap(item["title"], title_size, True, tw)
    ty = y + 23
    for ln in lines:
        c.draw_text_top(tx, ty, ln, title_size, True, INK)
        ty += int(title_size * 1.12)
    # sub
    sub_lines = c.wrap(item["sub"], sub_size, False, tw)
    ty += 2
    for ln in sub_lines:
        c.draw_text_top(tx, ty, ln, sub_size, False, colors["sub"])
        ty += int(sub_size * 1.25)
    return ty


def headline_text_only(c, x, y, w, item, title_size, sub_size, colors):
    # tag + date row, then title + sub across full width (for hero layout)
    bw = tag_badge(c, x, y + 2, item["tag"])
    date_chip(c, x + bw + 8, y + 2, item["date"])
    lines = c.wrap(item["title"], title_size, True, w)
    ty = y + 20
    for ln in lines:
        c.draw_text_top(x, ty, ln, title_size, True, colors["ink"])
        ty += int(title_size * 1.12)
    ty += 2
    for ln in c.wrap(item["sub"], sub_size, False, w):
        c.draw_text_top(x, ty, ln, sub_size, False, colors["sub"])
        ty += int(sub_size * 1.25)
    return ty


def secondary_cell(c, x, y, w, h, item, title_size=14, scene_w=74, colors=None):
    colors = colors or {"ink": INK, "sub": (70, 72, 78), "rule": RULE}
    c.fill_rect(x, y, scene_w, h, (236, 234, 228))
    c.rect(x, y, scene_w, h, colors["rule"], 1)
    scenes.SCENES[item["scene"]](c, x + 1, y + 1, scene_w - 2, h - 2)
    tx = x + scene_w + 8
    tw = w - scene_w - 8
    # title: up to 2 lines
    lines = c.wrap(item["title"], title_size, True, tw)[:2]
    ty = y + 1
    lh = title_size + 2
    for ln in lines:
        c.draw_text_top(tx, ty, ln, title_size, True, colors["ink"])
        ty += lh
    # sub: 1 line at 10, truncated
    sub = item["sub"]
    while c.text_width(sub, 10, False) > tw and len(sub) > 4:
        sub = sub[:-4] + "…"
    c.draw_text_top(tx, ty, sub, 10, False, colors["sub"])
    ty += 12
    # date + tag
    bw = tag_badge(c, tx, ty, item["tag"])
    date_chip(c, tx + bw + 6, ty, item["date"])


LIGHT = {"bg": PAPER, "ink": INK, "sub": (60, 62, 68), "muted": MUTED,
         "rule": RULE, "num_bg": (255, 255, 255)}
DARK = {"bg": (18, 24, 38), "ink": (238, 238, 232), "sub": (198, 202, 210),
        "muted": (168, 174, 186), "rule": (72, 80, 100), "num_bg": (28, 36, 56)}

# version params: masthead, numbers, h1, h2, h3, mlabel, m_cols, m_row, m_title,
# m_scene, qlabel, qrow, qsize, hero (H1 full-width scene band + H2/H3 side by side)
LAYOUTS = {
    "v2": dict(masthead=72, numbers=46, h1=130, h2=94, h3=94, mlabel=16,
               m_cols=2, m_row=63, m_title=14, m_scene=74, qlabel=14, qrow=12,
               qsize=10, hero=False, theme="light"),
    "v3": dict(masthead=68, numbers=46, h1=210, h2=110, h3=110, mlabel=16,
               m_cols=2, m_row=62, m_title=14, m_scene=74, qlabel=14, qrow=12,
               qsize=10, hero=True, theme="light"),
    "v4": dict(masthead=76, numbers=46, h1=160, h2=110, h3=110, mlabel=16,
               m_cols=3, m_row=68, m_title=13, m_scene=60, qlabel=14, qrow=14,
               qsize=11, hero=False, theme="light"),
    "v5": dict(masthead=72, numbers=46, h1=130, h2=94, h3=94, mlabel=16,
               m_cols=2, m_row=63, m_title=14, m_scene=74, qlabel=14, qrow=12,
               qsize=10, hero=False, theme="dark"),
    "v6": dict(masthead=64, numbers=40, h1=122, h2=90, h3=90, mlabel=16,
               m_cols=2, m_row=65, m_title=14, m_scene=90, qlabel=14, qrow=12,
               qsize=10, hero=False, theme="light", legend=True),
}


def render(layout_name="v2"):
    L = LAYOUTS[layout_name]
    colors = LIGHT if L["theme"] == "light" else DARK
    c = Canvas(W, H, colors["bg"])
    y = 0
    # ---- masthead ----
    c.fill_rect(0, 0, W, L["masthead"], NAVY)
    c.draw_text_top(MARGIN, 8, N.MASTHEAD, 32, True, (255, 255, 255))
    c.draw_text_top(MARGIN, L["masthead"] - 28, "Saturday, December 5, 2026 — The world in one picture",
                    15, False, (190, 200, 220))
    dc = N.DATE_CHECK
    dw = c.text_width(dc, 13, False)
    c.draw_text_top(W - MARGIN - dw, 10, dc, 13, False, (255, 210, 120))
    c.draw_text_top(W - MARGIN - c.text_width("40 STORIES · 7 REGIONS", 13, True),
                    L["masthead"] - 28, "40 STORIES · 7 REGIONS", 13, True, (255, 210, 120))
    y = L["masthead"]
    # ---- numbers bar ----
    c.fill_rect(0, y, W, L["numbers"], colors["num_bg"])
    c.hline(0, y + L["numbers"] - 1, W, colors["rule"], 1)
    c.draw_text_top(MARGIN, y + 4, "THE DAY IN", 13, True, colors["muted"])
    c.draw_text_top(MARGIN, y + 22, "NUMBERS", 13, True, colors["muted"])
    nx = MARGIN + 110
    seg = (CW - 110) // len(N.NUMBERS)
    for i, (val, lab) in enumerate(N.NUMBERS):
        cx = nx + i * seg
        c.draw_text_top(cx, y + 2, val, 23, True, NAVY if L["theme"] == "light" else (140, 170, 230))
        c.draw_text_top(cx, y + 28, lab, 11, False, colors["muted"])
        if i:
            c.vline(cx - 8, y + 6, 34, colors["rule"], 1)
    y += L["numbers"]
    # ---- headlines ----
    if L["hero"]:
        # H1: full-width scene band on top, text below
        band = 120
        c.fill_rect(MARGIN, y, CW, band, (230, 230, 228))
        c.rect(MARGIN, y, CW, band, colors["rule"], 1)
        scenes.SCENES[N.HEADLINES[0]["scene"]](c, MARGIN + 2, y + 2, CW - 4, band - 4)
        y += band
        headline_text_only(c, MARGIN, y + 2, CW, N.HEADLINES[0], 27, 15, colors)
        y += L["h1"] - band
        c.hline(MARGIN, y, CW, colors["rule"], 1)
        # H2/H3 side by side
        col_w = (CW - 12) // 2
        headline_block(c, MARGIN, y + 1, col_w, L["h2"] - 1, N.HEADLINES[1], 20, 13, 140, colors)
        headline_block(c, MARGIN + col_w + 12, y + 1, col_w, L["h3"] - 1, N.HEADLINES[2], 20, 13, 140, colors)
        y += L["h2"]
    else:
        headline_block(c, MARGIN, y, CW, L["h1"], N.HEADLINES[0], 27, 15, 210, colors)
        y += L["h1"]
        c.hline(MARGIN, y, CW, colors["rule"], 1)
        headline_block(c, MARGIN, y + 1, CW, L["h2"] - 1, N.HEADLINES[1], 23, 13, 150, colors)
        y += L["h2"]
        c.hline(MARGIN, y, CW, colors["rule"], 1)
        headline_block(c, MARGIN, y + 1, CW, L["h3"] - 1, N.HEADLINES[2], 23, 13, 150, colors)
        y += L["h3"]
    # ---- secondary header ----
    c.fill_rect(0, y, W, L["mlabel"], NAVY2)
    c.draw_text_top(MARGIN, y + 1, "MORE TOP STORIES", 13, True, (255, 255, 255))
    y += L["mlabel"]
    # ---- secondary grid ----
    cols = L["m_cols"]
    col_w = (CW - 12 * (cols - 1)) // cols
    rows = (len(N.SECONDARY) + cols - 1) // cols
    for i, item in enumerate(N.SECONDARY):
        r, col = divmod(i, cols)
        cx = MARGIN + col * (col_w + 12)
        cy = y + r * L["m_row"]
        secondary_cell(c, cx, cy, col_w, L["m_row"] - 6, item,
                       title_size=L["m_title"], scene_w=L["m_scene"], colors=colors)
    y += rows * L["m_row"]
    # ---- quick list header ----
    c.fill_rect(0, y, W, L["qlabel"], NAVY2)
    c.draw_text_top(MARGIN, y, "IN BRIEF", 13, True, (255, 255, 255))
    y += L["qlabel"]
    # ---- quick list: 2 cols ----
    qcol_w = (CW - 12) // 2
    qrows = 13
    for i, (qid, title, date, tag, region) in enumerate(N.QUICK):
        col, r = divmod(i, qrows)
        qx = MARGIN + col * (qcol_w + 12)
        qy = y + r * L["qrow"]
        t = title
        maxw = qcol_w - 62
        while c.text_width(t, L["qsize"], False) > maxw and len(t) > 4:
            t = t[:-4] + "…"
        c.disc(qx + 3, qy + L["qsize"] // 2, 2, REGION_COL[region])
        c.draw_text_top(qx + 9, qy, t, L["qsize"], False, colors["ink"])
        dw = c.text_width(date, L["qsize"], False)
        c.draw_text_top(qx + qcol_w - dw, qy, date, L["qsize"], False, colors["muted"])
    y += qrows * L["qrow"] + 4
    # ---- footer: region legend (optional), region bar, source line ----
    counts = {}
    for it in N.HEADLINES + N.SECONDARY:
        counts[it["region"]] = counts.get(it["region"], 0) + 1
    for (_, _, _, _, region) in N.QUICK:
        counts[region] = counts.get(region, 0) + 1
    order = ["NA", "EU", "ME", "ASIA", "AF", "LATAM", "GLOBAL"]
    total = sum(counts.values())
    if L.get("legend"):
        lx = MARGIN
        c.draw_text_top(lx, y, "REGIONS:", 10, True, colors["muted"])
        lx += c.text_width("REGIONS:", 10, True) + 8
        for reg in order:
            c.fill_rect(lx, y + 1, 8, 8, REGION_COL[reg])
            lx += 11
            t = f"{reg} {counts.get(reg, 0)}"
            c.draw_text_top(lx, y, t, 10, False, colors["muted"])
            lx += c.text_width(t, 10, False) + 14
        y += 12
        bar_h, gap = 5, 6
    else:
        bar_h, gap = 6, 9
    bx = MARGIN
    for reg in order:
        n = counts.get(reg, 0)
        bw = max(8, int(CW * n / total))
        c.fill_rect(bx, y, bw, bar_h, REGION_COL[reg])
        bx += bw
    y += bar_h + gap
    c.draw_text_top(MARGIN, y, "Sources: BLS · U.S. Army · UKMTO · RBI · Reuters · AP · WSJ · CNN · MarketWatch · CoinGlass",
                    11, False, colors["muted"])
    c.draw_text_top(W - MARGIN - c.text_width("All dates UTC unless noted", 11, False), y,
                    "All dates UTC unless noted", 11, False, colors["muted"])
    assert y + 11 <= H, f"layout {layout_name} overflow: y={y}"
    return c


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(outdir):
        outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(outdir, exist_ok=True)
    version = os.environ.get("VERSION", "v6")
    data = render(version).to_png()
    path = os.path.join(outdir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}: {len(data)} bytes ({version})")


if __name__ == "__main__":
    main()
