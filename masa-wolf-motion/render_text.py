#!/usr/bin/env python3
"""Render Masa & Wolf scenes (1080x1920) + Arabic text overlay PNGs.
PIL raqm, Noto Sans Arabic Bold. No emoji, no ':' , no '…' glyphs.
Text uses '...' (ASCII dots) where the story has an ellipsis.
"""
from PIL import Image, ImageDraw, ImageFont
import glob, os

D = "/home/hatch/workspace/your_files/masa-wolf-motion"
W, H = 1080, 1920
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
WHITE = (255, 255, 255, 255)
PINK = (244, 143, 177, 255)
DARK = (20, 20, 30, 255)

def font(size):
    return ImageFont.truetype(FONT_BOLD, size, layout_engine=ImageFont.Layout.RAQM)

SCENES = {
    1: ("media-generation-masa-wolf-scene-1-forest-0-406f08d1-47b5-4076-99ae-d462f566a018.webp",
        "في غابةٍ خضراءَ جميلة، كانت تعيش ماسة"),
    2: ("media-generation-masa-wolf-scene-2-wolf-peeking-0-1b44908d-2f72-4847-a870-9d5c99bb7964.webp",
        "وفجأةً... سمعت صوتاً خلف الشجرة!"),
    3: ("media-generation-masa-wolf-scene-3-friends-smil-0-926ba666-1bcf-436e-a1fb-c7fd0e365de5.webp",
        "كان ذئباً صغيراً لطيفاً... ابتسم وقال لا تخافي، أنا صديق!"),
    4: ("media-generation-masa-wolf-scene-4-playing-0-74767e1c-0bbd-46ac-bb12-41dba440d786.webp",
        "لعبا معاً طوال اليوم وغنّيا تحت الشجرة الكبيرة"),
    5: ("media-generation-masa-wolf-scene-5-sunset-0-64a50368-a611-4cbc-bc6c-04489740560c.webp",
        "ومن يومها صار الذئب أفضل صديقٍ لماسة... فالصداقة أجمل هدية"),
}

def wrap_text(d, text, fnt, max_w):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def centered(d, y, text, fnt, fill):
    bbox = d.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    d.text(((W - tw) / 2 - bbox[0], y - bbox[1]), text, font=fnt, fill=fill)

for i, (src, text) in SCENES.items():
    # scene still 1080x1920
    im = Image.open(os.path.join(D, src)).convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(os.path.join(D, f"scene-{i}.png"))
    print(f"scene-{i}.png saved")

    # transparent text overlay
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    bf = font(68)
    lines = wrap_text(d, text, bf, 920)
    lh = 96
    card_h = len(lines) * lh + 70
    card_top = 1800 - card_h
    d.rounded_rectangle([40, card_top, W - 40, 1800], radius=36,
                        fill=(10, 10, 25, 165))
    y = card_top + 35
    for ln in lines:
        centered(d, y, ln, bf, WHITE)
        y += lh
    if i == 1:
        # title at top
        tf = font(140)
        centered(d, 96, "ماسة والذئب", tf, DARK)
        centered(d, 92, "ماسة والذئب", tf, WHITE)
        d.rounded_rectangle([W // 2 - 130, 290, W // 2 + 130, 302], radius=6, fill=PINK)
    ov.save(os.path.join(D, f"text-{i}.png"))
    print(f"text-{i}.png saved ({len(lines)} lines)")
print("done")
