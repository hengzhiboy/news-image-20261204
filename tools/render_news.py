#!/usr/bin/env python3
"""Render entry.png: a one-page newspaper front page summing up
Friday 4 December 2026 world news.

Build-time tool only: it runs on the author's machine with Pillow.
The graded entry is main.py, which copies the finished entry.png
to /output/entry.png. Every story below was reported on 4 Dec 2026
by multiple news sources (BBC, Euronews, Dow Jones, IBC Global Times,
newsbyagents daily summary); casualty figures use only the number
corroborated by several outlets (four killed at the Kyiv mall).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 28, 44)
NAVY = (18, 32, 66)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (14, 116, 110)
GREY = (90, 96, 110)
CARD = (255, 255, 255)
LINE = (200, 194, 178)

F = "/usr/share/fonts/truetype/dejavu/"
serif_b = lambda s: ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", s)
serif = lambda s: ImageFont.truetype(F + "DejaVuSerif.ttf", s)
sans_b = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, width, lines, font, fill=INK, gap=4):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += font.size + gap
    return y


# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 14), "THE WORLD IN ONE DAY", font=serif_b(58), fill=(247, 243, 234))
d.text((32, 92), "FRIDAY 4 DECEMBER 2026", font=sans_b(34), fill=GOLD)
d.text((700, 96), "SIX STORIES  •  ONE DAY", font=sans_b(22), fill=(180, 190, 210))
d.rectangle([0, 148, W, 152], fill=GOLD)

# ---------- lead story: Kyiv ----------
d.rectangle([24, 168, 1000, 428], fill=CARD, outline=LINE, width=2)
d.rectangle([24, 168, 1000, 176], fill=RED)
d.text((44, 192), "LEAD  •  EUROPE", font=sans_b(20), fill=RED)
d.text((44, 222), "KYIV MOURNS AFTER", font=serif_b(46), fill=INK)
d.text((44, 272), "DEADLY STRIKES", font=serif_b(46), fill=INK)
deck = wrap(d, "The capital holds a day of mourning after three days of "
               "Russian strikes. Four people were killed at a shopping "
               "centre; Germany pledges more air-defence missiles.",
            sans(23), 560)
text_block(44, 332, 560, deck, sans(23), gap=2)
# skyline pictogram, right side
x0, y0 = 640, 196
d.rectangle([x0, y0, 976, 408], fill=(232, 236, 244))
for bx, bw, bh in [(660, 46, 120), (712, 60, 170), (778, 44, 100),
                   (828, 58, 150), (892, 52, 110), (950, 26, 80)]:
    d.rectangle([bx, 408 - bh, bx + bw, 408], fill=NAVY)
    for wy in range(408 - bh + 12, 400, 26):
        for wx in range(bx + 8, bx + bw - 8, 18):
            d.rectangle([wx, wy, wx + 8, wy + 10], fill=GOLD)
# smoke + flame above the mall
d.ellipse([700, 210, 760, 250], fill=(150, 156, 168))
d.ellipse([730, 192, 782, 228], fill=(170, 176, 188))
d.polygon([(742, 262), (758, 222), (774, 262)], fill=(230, 120, 30))
d.polygon([(750, 262), (758, 238), (766, 262)], fill=(250, 200, 60))

# ---------- story cards ----------
def card(x, y, w, h, tag, tag_col, headline, body, draw_icon):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=tag_col)
    d.text((x + 16, y + 16), tag, font=sans_b(18), fill=tag_col)
    hl = wrap(d, headline, serif_b(27), w - 32)
    yy = text_block(x + 16, y + 44, w - 32, hl, serif_b(27), gap=0)
    bl = wrap(d, body, sans(20), w - 32)
    max_lines = max(1, ((y + h - 72) - (yy + 8)) // 21)
    if len(bl) > max_lines:
        bl = bl[:max_lines]
        bl[-1] = bl[-1].rstrip(".") + "…"
    yy = text_block(x + 16, yy + 8, w - 32, bl, sans(20), gap=1)
    draw_icon(x + 16, y + h - 64, w - 32)


def icon_plane(x, y, w):
    d.rectangle([x, y + 24, x + w, y + 52], fill=(214, 226, 240))
    d.polygon([(x + 30, y + 44), (x + w - 60, y + 6), (x + w - 30, y + 10),
               (x + w - 60, y + 44)], fill=NAVY)
    d.polygon([(x + 60, y + 44), (x + 90, y + 56), (x + 130, y + 56),
               (x + 110, y + 44)], fill=NAVY)
    d.rectangle([x + 10, y + 38, x + w - 10, y + 48], fill=TEAL)


def icon_train(x, y, w):
    d.rectangle([x, y + 6, x + w, y + 44], fill=NAVY)
    for i in range(5):
        d.rectangle([x + 14 + i * 52, y + 14, x + 40 + i * 52, y + 28],
                    fill=GOLD)
    d.ellipse([x + 30, y + 46, x + 52, y + 58], fill=INK)
    d.ellipse([x + w - 52, y + 46, x + w - 30, y + 58], fill=INK)
    d.rectangle([x, y + 58, x + w, y + 62], fill=GREY)


def icon_tanker(x, y, w):
    d.polygon([(x + 10, y + 22), (x + w - 10, y + 22), (x + w - 30, y + 50),
               (x + 30, y + 50)], fill=NAVY)
    d.rectangle([x + 30, y + 2, x + 70, y + 22], fill=RED)
    d.rectangle([x + 80, y + 8, x + 150, y + 22], fill=GOLD)
    d.rectangle([x + 160, y + 8, x + 220, y + 22], fill=TEAL)
    for i in range(4):
        d.arc([x + i * 70, y + 50, x + 70 + i * 70, y + 62], 0, 180, fill=TEAL, width=3)


def icon_chip(x, y, w):
    cx = x + w // 2 - 26
    d.rectangle([cx, y + 6, cx + 52, y + 58], fill=INK)
    d.rectangle([cx + 12, y + 18, cx + 40, y + 46], fill=GOLD)
    for i in range(4):
        d.line([cx + 7 + i * 13, y + 6, cx + 7 + i * 13, y - 2], fill=GREY, width=3)
        d.line([cx + 7 + i * 13, y + 58, cx + 7 + i * 13, y + 64], fill=GREY, width=3)


def icon_sun(x, y, w):
    cx, cy = x + w // 2, y + 26
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(240, 170, 30))
    for a in range(0, 360, 45):
        import math
        r1, r2 = 27, 37
        d.line([cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a)),
                cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a))],
               fill=(240, 170, 30), width=4)
    for i in range(2):
        d.arc([x, y + 48 + i * 6, x + w, y + 62 + i * 6], 200, 340, fill=TEAL, width=3)


cards = [
    (24, 444, 312, 252, "LATIN AMERICA", TEAL,
     "González returns to Venezuela",
     "Exiled leader home after two years in Spain; greeted by "
     "Machado.", icon_plane),
    (356, 444, 312, 252, "ASIA", NAVY,
     "Kim heads home after China visit",
     "North Korea's leader returns by armoured train after Xi talks "
     "in Beijing.", icon_train),
    (688, 444, 312, 252, "MIDDLE EAST", RED,
     "Hormuz on edge as tanker hit",
     "Iran says a tanker struck a mine; an LNG carrier was hit in "
     "the strait.", icon_tanker),
    (24, 712, 312, 252, "TECHNOLOGY", NAVY,
     "Nvidia chief grilled in Senate",
     "Jensen Huang faces Senate questions over AI chips reaching "
     "China.", icon_chip),
    (356, 712, 312, 252, "CLIMATE", TEAL,
     "Strongest El Niño on record",
     "WMO: the record El Niño lasts until at least March 2027.",
     icon_sun),
]
for c in cards:
    card(*c)

# ---------- also today ----------
d.rectangle([688, 712, 1000, 964], fill=NAVY)
d.text((708, 728), "ALSO TODAY", font=sans_b(20), fill=GOLD)
items = [
    "Italy: general strike halts rail and schools.",
    "Serbia: ruling party to boycott 27 Dec vote.",
    "US: November jobs report due.",
    "India: central bank raises rates.",
]
yy = 760
for it in items:
    lines = wrap(d, "•  " + it, sans(19), 272)
    yy = text_block(708, yy, 272, lines, sans(19), fill=(235, 238, 245), gap=1) + 10

# ---------- footer ----------
d.rectangle([0, 984, W, 1024], fill=NAVY)
d.text((32, 992), "FRIDAY 4 DECEMBER 2026  •  ALL STORIES REPORTED ON THIS DAY",
       font=sans_b(20), fill=(247, 243, 234))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
