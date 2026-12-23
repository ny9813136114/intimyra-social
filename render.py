#!/usr/bin/env python3
"""Render an Intimyra carousel spec (social/queue/<date>-<id>.json) to 1080x1350 PNG slides
in social/media/<id>/slide-N.png. Fonts: Inter (Bold + Regular) must be installed.

Usage: python3 render.py social/queue/2026-12-24-too-early-test.json [more.json ...]

Spec "slides": the first is the cover ({"title", "kicker"?}), middle ones are points
({"title"?, "body"}), the last is the CTA ({"title", "body", "sources"}). Every slide gets the
footer "Education only, not medical advice · intimyra.com".
"""
import json, math, os, sys
import cairocffi as cairo

W, H = 1080, 1350
BG = (42 / 255, 24 / 255, 56 / 255)       # #2A1838 brand plum
INK = (251 / 255, 249 / 255, 252 / 255)   # near white
SOFT = (220 / 255, 212 / 255, 228 / 255)
ORANGE = (1, 158 / 255, 109 / 255)        # brand orange
FONT = "Inter"


def font(c, size, bold=False):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def wrap(c, text, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if c.text_extents(t)[4] <= width or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def block(c, text, x, y, width, size, bold, rgb, lh=1.28, max_size_drop=0.6, max_h=None):
    """Draw wrapped text; shrink the size (down to max_size_drop) until it fits max_h. Returns new y."""
    s = size
    while True:
        font(c, s, bold)
        lines = wrap(c, text, width)
        h = len(lines) * s * lh
        if max_h is None or h <= max_h or s <= size * max_size_drop:
            break
        s -= 2
    c.set_source_rgb(*rgb)
    for i, ln in enumerate(lines):
        c.move_to(x, y + s + i * s * lh)
        c.show_text(ln)
    return y + h


def mark(c, cx, cy, r):
    """The Intimyra mark: white ellipse with an orange lens inside (same geometry as the logo)."""
    k = r / 153.0
    c.save(); c.translate(cx, cy); c.scale(131 * k, 153 * k)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*INK); c.fill()
    R = (153 ** 2 + 55 ** 2) / 110.0 * k
    off = R - 55 * k
    c.save()
    c.arc(cx - off, cy, R, 0, 2 * math.pi); c.clip()
    c.arc(cx + off, cy, R, 0, 2 * math.pi)
    c.set_source_rgb(*ORANGE); c.fill()
    c.restore()


def chrome(c, n, total):
    c.set_source_rgb(*BG); c.paint()
    c.set_source_rgba(1, 158 / 255, 109 / 255, 0.08); c.arc(W - 60, 120, 260, 0, 2 * math.pi); c.fill()
    mark(c, 96, 96, 34)
    font(c, 34, True); c.set_source_rgb(*INK); c.move_to(146, 108); c.show_text("Intimyra")
    font(c, 28); c.set_source_rgb(*SOFT)
    t = f"{n}/{total}"; c.move_to(W - 80 - c.text_extents(t)[4], 108); c.show_text(t)
    c.set_source_rgba(1, 1, 1, 0.12); c.rectangle(80, H - 130, W - 160, 2); c.fill()
    font(c, 26); c.set_source_rgb(*SOFT)
    c.move_to(80, H - 80); c.show_text("Education only, not medical advice · intimyra.com")


def render(spec_path):
    spec = json.load(open(spec_path))
    out = os.path.join("social", "media", spec["id"]); os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f.startswith("slide-"): os.remove(os.path.join(out, f))
    slides = spec["slides"]; total = len(slides)
    for i, s in enumerate(slides, 1):
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
        chrome(c, i, total)
        x, wid = 80, W - 160
        if i == 1:  # cover
            y = 330
            if s.get("kicker"):
                y = block(c, s["kicker"].upper(), x, y, wid, 34, True, ORANGE) + 40
            y = block(c, s["title"], x, y, wid, 92, True, INK, lh=1.15, max_h=620)
            font(c, 34, True); c.set_source_rgb(*ORANGE); c.move_to(x, H - 200); c.show_text("Swipe →")
        elif i == total:  # CTA + sources
            y = 300
            y = block(c, s["title"], x, y, wid, 70, True, INK, lh=1.15) + 40
            y = block(c, s["body"], x, y, wid, 42, False, SOFT) + 60
            if s.get("sources"):
                y = block(c, "Sources", x, y, wid, 32, True, ORANGE) + 14
                block(c, " · ".join(s["sources"]), x, y, wid, 32, False, SOFT, max_h=H - 200 - y)
        else:  # point
            y = 300
            font(c, 120, True); c.set_source_rgb(*ORANGE); c.move_to(x, y + 110); c.show_text(f"{i - 1:02d}")
            y += 170
            if s.get("title"):
                y = block(c, s["title"], x, y, wid, 64, True, INK, lh=1.15, max_h=330) + 36
            block(c, s["body"], x, y, wid, 46, False, SOFT, max_h=H - 200 - y)
        surf.write_to_png(os.path.join(out, f"slide-{i}.png"))
    print(f"{spec_path}: {total} slides -> {out}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        render(p)
