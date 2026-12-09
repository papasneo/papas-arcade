#!/usr/bin/env python3
"""Generate card placeholder images + composite images for Papas Arcade."""
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)
FONT_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

def font(path, size):
    return ImageFont.truetype(path, size)

def gradient(w, h, c1, c2):
    img = Image.new("RGB", (w, h), c1)
    px = img.load()
    for y in range(h):
        t = y / h
        px_row = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
        for x in range(0, w, 8):
            for dx in range(8):
                if x + dx < w:
                    px[x + dx, y] = px_row
    return img

def placeholder(slug, title_lines, sub, c1, c2, accent):
    W, H = 800, 450
    img = gradient(W, H, c1, c2)
    d = ImageDraw.Draw(img, "RGBA")
    # grid
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, 18))
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=(255, 255, 255, 18))
    # neon frame
    d.rectangle([14, 14, W - 14, H - 14], outline=accent + (255,), width=4)
    d.rectangle([24, 24, W - 24, H - 24], outline=accent + (90,), width=2)
    # title
    y = 110
    for line in title_lines:
        f = font(FONT_B, 64 if len(line) <= 10 else 52)
        bbox = d.textbbox((0, 0), line, font=f)
        tw = bbox[2] - bbox[0]
        d.text(((W - tw) / 2 + 3, y + 3), line, font=f, fill=(0, 0, 0, 160))
        d.text(((W - tw) / 2, y), line, font=f, fill=(255, 255, 255))
        y += 78
    if sub:
        f = font(FONT_R, 30)
        bbox = d.textbbox((0, 0), sub, font=f)
        d.text(((W - (bbox[2] - bbox[0])) / 2, y + 6), sub, font=f, fill=accent + (255,))
    f = font(FONT_R, 22)
    d.text((36, H - 52), "PAPAS ARCADE  ·  ARCHIVE", font=f, fill=(255, 255, 255, 170))
    img.save(os.path.join(ASSETS, f"{slug}.jpg"), quality=88)
    print("placeholder", slug)

CARDS = [
    ("breakable-chocolate", ["ペンペン", "レース"], "RACING GAME", (16, 8, 48), (90, 20, 90), (255, 92, 168)),
    ("elaborate-green", ["ぴたっと便 3D"], "無限収納パズル", (6, 40, 34), (10, 90, 70), (64, 255, 190)),
    ("electoral-teal", ["GIFT", "RUNNER"], "PROTOTYPE v0.7.5", (40, 28, 6), (110, 78, 18), (255, 209, 102)),
    ("medical-ivory", ["ぱぱずぱずる", "さばいばーず"], "タピオカ＆スイーツ", (52, 20, 44), (120, 50, 90), (255, 170, 220)),
    ("personal-bronze", ["ADAPTIVE", "HUNTER"], "Three Shot Pulse Gun", (28, 20, 10), (90, 60, 20), (255, 190, 80)),
    ("enthusiastic-red", ["BOMB", "SURVIVOR"], "サロン救出ミッション", (52, 8, 8), (120, 24, 16), (255, 110, 80)),
    ("existing-silver", ["余命100歩"], "呪われた村", (18, 18, 30), (50, 44, 84), (170, 160, 255)),
    ("last-ward", ["LAST WARD"], "午前二時の病棟", (8, 14, 28), (16, 44, 66), (120, 220, 255)),
    ("tonakul", ["隣、来る？"], "となり、くる？", (10, 30, 44), (20, 80, 100), (110, 230, 255)),
    ("simple-aquamarine", ["BREAK", "SURVIVOR"], "DEFEND · EVOLVE · SURVIVE", (6, 34, 44), (12, 90, 110), (90, 240, 255)),
]
for args in CARDS:
    placeholder(*args)

# --- patapata featured composite: umeda bg + title logo ---
bg = Image.open("/home/hatch/workspace/satoko-fever-game/backgrounds/1-osaka-umeda.png").convert("RGB")
bg = bg.resize((1200, 675))
logo = Image.open("/home/hatch/workspace/satoko-fever-game/assets/title_logo.png").convert("RGBA")
lw = 760
logo = logo.resize((lw, int(logo.height * lw / logo.width)))
canvas = bg.copy()
# darken bottom for logo readability
overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.rectangle([0, 380, 1200, 675], fill=(10, 4, 30, 130))
canvas = Image.alpha_composite(canvas.convert("RGBA"), overlay)
canvas.alpha_composite(logo, ((1200 - lw) // 2, 675 - logo.height - 28))
canvas.convert("RGB").save(os.path.join(ASSETS, "patapata-satoko.jpg"), quality=90)
print("patapata composite done")

# --- tokimeki card: center-crop title art to landscape ---
t = Image.open("/home/hatch/workspace/tokimeki-satoko/images/title.png").convert("RGB")
w, h = t.size
target_h = int(w * 675 / 1200)
top = max(0, (h - target_h) // 3)
t = t.crop((0, top, w, top + target_h)).resize((1200, 675))
t.save(os.path.join(ASSETS, "tokimeki.jpg"), quality=90)
print("tokimeki card done")

# --- portal icons ---
for size, name in [(512, "icon-512.png"), (192, "icon-192.png")]:
    img = gradient(size, size, (16, 6, 40), (70, 16, 110))
    d = ImageDraw.Draw(img)
    d.rectangle([size*0.06, size*0.06, size*0.94, size*0.94], outline=(255, 92, 168), width=max(4, size//64))
    f = font(FONT_B, int(size * 0.42))
    txt = "PA"
    bbox = d.textbbox((0, 0), txt, font=f)
    d.text(((size - (bbox[2]-bbox[0]))/2, (size - (bbox[3]-bbox[1]))/2 - bbox[1]), txt, font=f, fill=(255, 255, 255))
    f2 = font(FONT_R, int(size * 0.09))
    d.text((size*0.5, size*0.82), "ARCADE", font=f2, fill=(110, 230, 255), anchor="mm")
    img.save(os.path.join(ROOT, name))
print("icons done")
