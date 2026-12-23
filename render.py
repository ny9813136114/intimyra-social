#!/usr/bin/env python3
"""Render an Intimyra carousel spec (social/queue/<date>-<id>.json) to 1080x1350 PNG slides
in social/media/<id>/slide-N.png. English and Hindi. Text is laid out with Pango (it shapes Devanagari
correctly; plain cairo text does not). Fonts come from fonts/ (Inter + Noto Sans Devanagari).
Needs: sudo apt-get install -y python3-gi python3-gi-cairo gir1.2-pango-1.0

Usage: /usr/bin/python3 render.py social/queue/2026-12-24-too-early-test.json [more.json ...]

Spec "slides": the first is the cover ({"title", "kicker"?}), middle ones are points
({"title"?, "body", "highlight"?: [phrases of the body shown in orange]}), the last is the CTA ({"title", "body", "sources"}). Every slide gets the
footer "Education only, not medical advice · intimyra.com". "lang": "hi" gives Hindi labels.
"""
import json, math, os, sys

os.environ["FONTCONFIG_FILE"] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "fonts.conf")
import cairo
import gi
gi.require_version("Pango", "1.0"); gi.require_version("PangoCairo", "1.0")
from gi.repository import GLib, Pango, PangoCairo

W, H = 1080, 1350
BG = (42 / 255, 24 / 255, 56 / 255)       # #2A1838 brand plum
INK = (251 / 255, 249 / 255, 252 / 255)   # near white
SOFT = (220 / 255, 212 / 255, 228 / 255)
ORANGE = (1, 158 / 255, 109 / 255)        # brand orange
FONT = "Inter, Noto Sans Devanagari"
LABELS = {"en": ("Swipe →", "Sources"), "hi": ("आगे देखें →", "स्रोत")}


def layout(c, text, size, bold=False, width=None, lh=None, highlight=()):
    lay = PangoCairo.create_layout(c)
    d = Pango.FontDescription(FONT)
    d.set_weight(Pango.Weight.BOLD if bold else Pango.Weight.NORMAL)
    d.set_absolute_size(size * Pango.SCALE)
    lay.set_font_description(d)
    m = GLib.markup_escape_text(text)
    for h in highlight:
        h = GLib.markup_escape_text(h)
        m = m.replace(h, f'<span foreground="#FF9E6D" weight="bold">{h}</span>', 1)
    lay.set_markup(m, -1)
    if width:
        lay.set_width(int(width * Pango.SCALE)); lay.set_wrap(Pango.WrapMode.WORD)
    if lh:  # line height = lh x font size, whatever font a line uses
        a = Pango.AttrList.new() if lay.get_attributes() is None else lay.get_attributes()
        a.insert(Pango.attr_line_height_new_absolute(int(size * lh * Pango.SCALE)))
        lay.set_attributes(a)
    return lay


def line(c, text, x, base, size, bold, rgb, right=False):
    """One line of text with its baseline at y = base."""
    lay = layout(c, text, size, bold)
    if right: x -= lay.get_pixel_size()[0]
    c.set_source_rgb(*rgb); c.move_to(x, base - lay.get_baseline() / Pango.SCALE); PangoCairo.show_layout(c, lay)


def block(c, text, x, y, width, size, bold, rgb, lh=1.28, max_size_drop=0.6, max_h=None, highlight=()):
    """Draw wrapped text; shrink the size (down to max_size_drop) until it fits max_h. Returns new y."""
    if any("\u0900" <= ch <= "\u097f" for ch in text): lh += 0.16  # room for matras
    s = size
    while True:
        lay = layout(c, text, s, bold, width, lh, highlight)
        w, h = lay.get_pixel_size()
        if (max_h is None or h <= max_h) and w <= width: break
        if s <= size * max_size_drop: raise SystemExit(f"text does not fit on the slide: {text[:80]}")
        s -= 2
    c.set_source_rgb(*rgb); c.move_to(x, y); PangoCairo.show_layout(c, lay)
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
    line(c, "Intimyra", 146, 108, 34, True, INK)
    line(c, f"{n}/{total}", W - 80, 108, 28, False, SOFT, right=True)
    c.set_source_rgba(1, 1, 1, 0.12); c.rectangle(80, H - 130, W - 160, 2); c.fill()
    line(c, "Education only, not medical advice · intimyra.com", 80, H - 80, 26, False, SOFT)


def render(spec_path):
    spec = json.load(open(spec_path, encoding="utf-8")); swipe, src = LABELS[spec.get("lang", "en")]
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
            if s.get("sub"):
                block(c, s["sub"], x, y + 34, wid, 42, False, SOFT, max_h=H - 290 - y)
            line(c, swipe, x, H - 200, 34, True, ORANGE)
        elif i == total:  # CTA + sources
            y = 300
            y = block(c, s["title"], x, y, wid, 70, True, INK, lh=1.15) + 40
            y = block(c, s["body"], x, y, wid, 42, False, SOFT) + 60
            if s.get("sources"):
                y = block(c, src, x, y, wid, 32, True, ORANGE) + 14
                block(c, " · ".join(s["sources"]), x, y, wid, 32, False, SOFT, max_h=H - 200 - y)
        else:  # point
            y = 300
            line(c, f"{i - 1:02d}", x, y + 110, 120, True, ORANGE)
            y += 170
            if s.get("title"):
                y = block(c, s["title"], x, y, wid, 64, True, INK, lh=1.15, max_h=330) + 36
            if s.get("title"): block(c, s["body"], x, y, wid, 46, False, SOFT, max_h=H - 200 - y)
            else: block(c, s["body"], x, y, wid, 72 if len(s["body"]) < 110 else 60, False, INK, lh=1.3, max_h=H - 200 - y, highlight=s.get("highlight", ()))
        surf.write_to_png(os.path.join(out, f"slide-{i}.png"))
    print(f"{spec_path}: {total} slides -> {out}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        render(p)
