#!/usr/bin/env python3
"""Title cards v2 for the Masa & Kinda train clip: opening + ending 'ماسة وكندا'.
PIL + raqm, Noto Sans Arabic Bold. Heart drawn as a shape (no glyph chars)."""
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1080, 1920
AR = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
TITLE = "ماسة وكندا"


def gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / (h - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return img


def heart(d, cx, cy, s, color):
    # heart from two circles + triangle, drawn as polygon
    pts = []
    for a in range(0, 360):
        r = math.radians(a)
        x = 16 * math.sin(r) ** 3
        y = 13 * math.cos(r) - 5 * math.cos(2 * r) - 2 * math.cos(3 * r) - math.cos(4 * r)
        pts.append((cx + x * s / 16, cy - y * s / 16))
    d.polygon(pts, fill=color)


def star(d, cx, cy, r, color):
    pts = []
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy - rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def card(path, top, bottom, title_color, heart_color, bar_color):
    img = gradient(W, H, top, bottom)
    d = ImageDraw.Draw(img, "RGBA")
    # soft sun / glow circle
    d.ellipse([W // 2 - 320, 300, W // 2 + 320, 940], fill=(*heart_color, 40))
    heart(d, W // 2, 560, 150, heart_color)
    star(d, 220, 420, 26, bar_color)
    star(d, 860, 480, 20, bar_color)
    star(d, 800, 1500, 24, bar_color)
    star(d, 250, 1560, 18, bar_color)
    f = ImageFont.truetype(AR, 170, layout_engine=ImageFont.Layout.RAQM)
    d.text((W // 2, 880), TITLE, font=f, fill=title_color, anchor="mm",
           direction="rtl", language="ar")
    d.rounded_rectangle([W // 2 - 180, 1010, W // 2 + 180, 1026], radius=8, fill=bar_color)
    img.save(path)
    print("wrote", path)


card("/home/hatch/workspace/video-studio/remotion/public/title-open-v2.png",
     (191, 227, 242), (255, 246, 224), (31, 58, 95), (232, 93, 117), (201, 162, 39))
card("/home/hatch/workspace/video-studio/remotion/public/title-end-v2.png",
     (255, 154, 92), (123, 94, 167), (255, 255, 255), (255, 214, 120), (232, 200, 106))
