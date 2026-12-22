#!/usr/bin/env python3
"""Generate the 1200x900 OG share card for MoCo Crust (flat design -> light PNG)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1200, 900
INK = (24, 19, 16)        # #181310
CREAM = (245, 234, 212)   # #f5ead4
TOMATO = (217, 58, 38)    # #d93a26
CRUST = (226, 169, 79)    # #e2a94f
DIM = (160, 145, 120)

img = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(img)

def font(path, size, index=0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except Exception:
        return ImageFont.load_default()

SERIF = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
SANS = "/System/Library/Fonts/Supplemental/Avenir Next.ttc"

kicker = font(SANS, 30)
brand = font(SERIF, 150)
sub = font(SERIF, 46, 0)
tiny = font(SANS, 26)

def centered(y, text, f, fill, ls=0):
    if ls:
        text = (" " * ls).join(list(text)).replace("   ", " ")
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)

centered(70, "NEW YORK-INSPIRED PIZZA  \u00b7  WINE  \u00b7  COCKTAILS", kicker, TOMATO)
centered(150, "MoCo Crust", brand, CREAM)

# pizza-slice motif: wedge resting on a rounded crust bar (flat design)
cx = W // 2
top_y, base_y, half = 340, 560, 175
d.polygon([(cx, top_y), (cx - half, base_y), (cx + half, base_y)], fill=TOMATO)
bar_l, bar_r, bar_t, bar_b = cx - half - 22, cx + half + 22, base_y - 4, base_y + 40
bar_cy, bar_r_ = (bar_t + bar_b) // 2, 22
d.rectangle([(bar_l + bar_r_, bar_t), (bar_r - bar_r_, bar_b)], fill=CRUST)
d.ellipse([bar_l, bar_t, bar_l + 2 * bar_r_, bar_b], fill=CRUST)
d.ellipse([bar_r - 2 * bar_r_, bar_t, bar_r, bar_b], fill=CRUST)
# pepperoni dots + basil leaves inside the wedge
for px, py, r in ((cx - 62, 480, 20), (cx + 56, 500, 20), (cx - 8, 430, 16), (cx + 36, 462, 14), (cx, 512, 15)):
    d.ellipse([px - r, py - r, px + r, py + r], fill=(190, 40, 26))
for px, py in ((cx - 100, 522), (cx + 92, 470), (cx + 10, 480)):
    d.ellipse([px - 10, py - 6, px + 10, py + 6], fill=(86, 120, 60))
    d.line([(px - 9, py), (px + 9, py)], fill=(40, 70, 30), width=2)

centered(640, "Opens Monday, December 28", sub, CREAM)
centered(706, "1907 Seminary Road \u00b7 Silver Spring, MD", sub, DIM)
centered(826, "EIGHT SPECIALTY PIES  \u00b7  WEEKEND PASTA  \u00b7  CRAFTED COCKTAILS", tiny, CRUST)

img.save("public/og.png", optimize=True)
print("og.png", os.path.getsize("public/og.png"), "bytes")
